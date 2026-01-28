import { defineStore } from 'pinia'
import {ref, computed, reactive} from 'vue'
import axios from "axios"
import Map from 'ol/Map.js'
import View from 'ol/View.js'
import {Draw, Modify, Select, Snap} from 'ol/interaction.js'
import {OSM, Vector as VectorSource} from 'ol/source.js'
import {Tile as TileLayer, Vector as VectorLayer} from 'ol/layer.js'
import * as proj from "ol/proj"
import {fromLonLat} from "ol/proj"
import {Fill, Icon, Stroke, Style} from "ol/style"
import * as style from "ol/style"
import {Feature} from "ol"
import {Point} from "ol/geom"
import {Vector} from "ol/layer";



type State = {
    map: Map,
    isDrawing: Boolean,
    vector: VectorLayer<any>,
    raster: TileLayer<any>,
    point: Draw,
    latitude: number,
    longitude: number,
    longitudeLinkStart: number,
    latitudeLinkStart: number,
    longitudeLinkEnd: number,
    latitudeLinkEnd: number,
    clickedDetailId: string,
    listOfPointFeatures: Feature<any>[],
    listOfIconFeatures: Feature<any>[],
    showMapAlert: Boolean,
}

export const useMapStore = defineStore('map', {
    state: (): State => ({
        map: new Map({}),
        isDrawing: false,
        vector: new VectorLayer({}),
        raster: new TileLayer({}),
        point: new Draw({
            type: 'Point',
        }),
        latitude: 0.0,
        longitude: 0.0,
        clickedDetailId: "",
        listOfPointFeatures: [],
        listOfIconFeatures: [],
        longitudeLinkStart: 0.0,
        latitudeLinkStart: 0.0,
        longitudeLinkEnd: 0.0,
        latitudeLinkEnd: 0.0,
        showMapAlert: false,
    }),


    actions: {

        recenterToLocality(long, lat) {
            this.map.getView().animate({
                center: fromLonLat([long, lat]),
                duration: 1000,
                zoom: 20
            })
        },

        recenterToLocalityRight(resolution, long, lat) {
            const move = -0.00055+(resolution-1024)*(-0.0014+0.00055)/(2520-1024)
            this.map.getView().animate({
                center: fromLonLat([long+move, lat]),
                duration: 1000,
                zoom: 20
            })
        },

        openDetailFromMap(id) {
            this.clickedDetailId = id
        },

        drawPointsForActivities(activities = []) {

            this.listOfIconFeatures = []

            activities.map((activity) => {
                this.drawPointWithIcon(activity.longitude, activity.latitude, activity)
            })

            // Create a new VectorLayer for the Point feature
            const activityLayer = new VectorLayer({
                source: new VectorSource({
                    features: this.listOfIconFeatures,
                }),
            })


            // Add the new VectorLayer to your map
            this.map.addLayer(activityLayer)

        },
        
        drawPointWithIcon(long, lat, activity) {
            if (activity.id && activity.user_id) {
                const activityFeature = new Feature({
                    geometry: new Point(proj.fromLonLat([long, lat])),
                })

                // Attach additional data to the point feature
                activityFeature.setProperties({
                    activityId: activity.id,
                    activityName: activity.title,
                })

                // Create a custom image by drawing the circle and icon onto a canvas
                const canvas = document.createElement('canvas');
                const context = canvas.getContext('2d');
                canvas.width = 50; // Set the width of the canvas
                canvas.height = 50; // Set the height of the canvas

                // Draw the circle
                context.beginPath();
                context.arc(25, 25, 20, 0, 2 * Math.PI);
                context.fillStyle = 'rgba(235, 235, 235, 0.8)';
                context.fill();
                context.strokeStyle = 'rgba(150, 150, 150, 0.8)';
                context.lineWidth = 1;
                context.stroke();

                // Draw the icon
                const icon = new Image();
                icon.src = "../src/assets/images/forestIcon.png";

                icon.onload = function () {
                    context.drawImage(icon, 12.5, 12.5, 25, 25); // Adjust the position and size as needed

                    // Define the custom style with the canvas as the source
                    const customStyle = new Style({
                        image: new Icon({
                            img: canvas,
                            imgSize: [canvas.width, canvas.height],
                            anchor: [0.5, 0.5], // Adjust the anchor as needed
                            anchorXUnits: 'fraction',
                            anchorYUnits: 'fraction',
                            scale: 1
                        })
                    });

                    // Customize the style for the Point feature
                    activityFeature.setStyle(customStyle)
                }

                this.listOfIconFeatures.push(activityFeature)

                return activityFeature
            }

        },


        prepareMapForDrawing(state) {
            this.isDrawing = true
            this.raster = new TileLayer({
                source: new OSM(),
            })

             this.vector = new VectorLayer({
                source: new VectorSource(),
            })

            this.point = new Draw({
                source: this.vector.getSource() as VectorSource,
                type: 'Point',
            })

            this.map.addInteraction(this.point)


            // Listen for the 'drawend' event to get the coordinates
            this.point.on('drawend', (event) => {
                const feature = event.feature
                const coordinates = proj.toLonLat(feature.getGeometry().getCoordinates())
                // OL coordinates are in EPSG:3857 so we need to transform them to EPSG:4326


                if (state === "activity") {
                    this.longitude = coordinates[0]
                    this.latitude = coordinates[1]
                } else if (state === "linkStart") {
                    this.longitudeLinkStart = coordinates[0]
                    this.latitudeLinkStart = coordinates[1]
                } else if (state === "linkEnd") {
                    this.longitudeLinkEnd = coordinates[0]
                    this.latitudeLinkEnd = coordinates[1]
                }




                const snap = new Snap({
                    source: this.vector.getSource() as VectorSource,
                })
                this.map.removeInteraction(this.point)

                this.showMapAlert = true

                setTimeout(() => {
                    this.showMapAlert = false
                }, 3000)

            })


            const snap = new Snap({
                source: this.vector.getSource() as VectorSource,
            })

        },

        addPoint() {
            if (!this.isDrawing) {
                return
            }

        },

        closeDrawingMode() {
            this.isDrawing = false
            this.map.removeInteraction(this.point)
            this.map.removeInteraction(this.vector)
            this.map.removeInteraction(this.raster)
        }
    }
})
