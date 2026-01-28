<template>
    <div ref="map" @click="addsPoint" class="map"></div>
    <div id="popup" class="ol-popup">
        <a href="#" id="popup-closer" class="ol-popup-closer"></a>
        <div id="popup-content"></div>
    </div>
</template>

<script>
import Map from 'ol/Map.js';
import OSM from 'ol/source/OSM.js';
import TileLayer from 'ol/layer/Tile.js';
import View from 'ol/View.js';
import Config from '@/config'
import EsriJSON from 'ol/format/EsriJSON.js';
import VectorSource from 'ol/source/Vector.js';
import XYZ from 'ol/source/XYZ.js';
import {Fill, Stroke, Style} from 'ol/style.js';
import {Vector as VectorLayer} from 'ol/layer.js';
import {createXYZ} from 'ol/tilegrid.js';
import {tile as tileStrategy} from 'ol/loadingstrategy.js';
import {Draw, Modify, Select, Snap} from 'ol/interaction.js';
import {useActivityStore} from "@/store/ActivityStore";
import {storeToRefs} from "pinia";
import {onMounted, ref, watch} from "vue";
import {useMapStore} from "@/store/MapStore";

import {Circle, Point} from "ol/geom";
import * as proj from "ol/proj";
import {Feature, Overlay} from "ol";
import * as source from "ol/source";
import * as geom from "ol/geom";
import * as style from "ol/style";
import Marker from 'ol-marker-feature';
import Popup from 'ol-popup';
import {Icon} from "ol/style";
import {Layer, Vector} from "ol/layer";
import * as clickedFeature from "ol/proj";
import {isAdminOrManager, keycloak} from "@/main";
import {useDivisionsStore} from "@/store/DivisionsStore";
import {useUserStore} from "@/store/UserStore";


export default {
    name: 'MapComponent',

    data() {
        return {
        }
    },

    mounted() {
        let customSource = new source.Vector({})

        // map initialization
        const serviceUrl =
            'https://services-eu1.arcgis.com/NPIbx47lsIiu2pqz/ArcGIS/rest/services/' +
            'Neptune_Coastline_Campaign_Open_Data_Land_Use_2014/FeatureServer/';
        const layer = '0';

        // Create a new map object
        this.map = new Map({
            target: this.$refs.map,
            layers: [
                new TileLayer({
                    source: new OSM(),
                    visible: true,
                }),

            ],
            view: new View({
                center: proj.fromLonLat(Config.mapCenterCoordinates),
                zoom: Config.mapZoom,
            })
        });

        this.map.getLayers().forEach(layer => {
            if (layer instanceof Vector) {
                const vectorSource = layer.getSource();
                const featuresToRemove = [];

                vectorSource.forEachFeature(feature => {
                    featuresToRemove.push(feature);

                });
            }
        });

    },

    methods: {
        addsPoint() {
            this.mapStore.addPoint()
        }
    },

    setup(props, {emit}) {
        const activityStore = useActivityStore()
        const { activities, selectedActivityId } = storeToRefs(activityStore)

        const userStore = useUserStore()
        const { users } = storeToRefs(userStore)

        const divisionsStore = useDivisionsStore()
        const { division } = storeToRefs(divisionsStore)

        const lastOpenedActivityId = ref(null)

        const mapStore = useMapStore()
        let { map, vector, raster } = storeToRefs(mapStore)

        const getForestIconStyle = () => {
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
                context.drawImage(icon, 12.5, 12.5, 25, 25);
            };

            // Define the default style with the canvas as the source
            const defaultStyle = new Style({
                image: new Icon({
                    img: canvas,
                    imgSize: [canvas.width, canvas.height],
                    anchor: [0.5, 0.5],
                    anchorXUnits: 'fraction',
                    anchorYUnits: 'fraction',
                    scale: 1,
                }),
            });

            return defaultStyle;
        }

        const resetStyles = () => {
            map.value.getLayers().forEach((layer) => {
                if (layer instanceof Vector) {
                    const vectorSource = layer.getSource();
                    vectorSource.forEachFeature((feature) => {
                        const defaultStyle = getForestIconStyle(); // Define your default style function
                        feature.setStyle(defaultStyle);
                    });
                }
            });
        }

        watch(() => selectedActivityId.value, () => {
            if (selectedActivityId.value) {
                resetStyles()
                updateStyleForSelectedActivity(selectedActivityId.value, "update")
            } else {
                updateStyleForSelectedActivity(selectedActivityId.value, "remove")
            }
        })

        onMounted(async () => {

            if (isAdminOrManager()) {
                await activityStore.fetchAllActivities(division.value.id)
                await userStore.fetchAllUsers()
            }

            else await activityStore.fetchAllUserActivities(keycloak.idTokenParsed.sub, division.value.id)

            if (activities.value.length !== 0) {
                map.value.getView().setCenter(proj.fromLonLat([activities.value[0].longitude, activities.value[0].latitude]))
                activities.value.map((activity) => {
                    activity.user = users.value.find(user => user.id === activity.user_id)
                })
            }


            let container = document.getElementById('popup');
            let content = document.getElementById('popup-content');
            let closer = document.getElementById('popup-closer');

            let overlay = new Overlay({
                element: container,
                autoPan: true,
                autoPanAnimation: {
                    duration: 150
                }
            });
            map.value.addOverlay(overlay);

            closer.onclick = function() {
                overlay.setPosition(undefined);
                closer.blur();
                return false;
            };



            // Event handler for the map click
            map.value.on("singleclick", function (event) {
                const clickedFeature = map.value.forEachFeatureAtPixel(event.pixel, function (feature) {
                    return feature;
                });

                if (clickedFeature) {
                    const activityId = clickedFeature.get("activityId");
                    const activityName = clickedFeature.get("activityName");

                    // Create a new style for the clicked feature
                    const newStyle = new Style({
                        image: new style.Circle({
                            radius: 22,
                            fill: new Fill({
                                color: 'rgba(210, 10, 10, 1)',
                            }),
                            stroke: new Stroke({
                                color: 'rgba(180, 0, 0, 0.8)',
                                width: 2,
                            }),
                        }),
                        text: new style.Text({
                            text: activityName,
                            font: 'bold 15px Arial',
                            fill: new Fill({
                                color: 'rgba(0, 0, 0, 1)',
                            }),
                            stroke: new Stroke({
                                color: 'rgba(255, 255, 255, 1)',
                                width: 4,
                            }),
                        }),
                    });

                    clickedFeature.setStyle(newStyle)

                    selectedActivityId.value = activityId


                    mapStore.openDetailFromMap(activityId);
                } else {
                    // resetStyles()
                }
            });


            const closePopup = () => {
                overlay.setPosition(undefined);
            }

            mapStore.drawPointsForActivities(activities.value)

        })

        // Define a function to handle style changes based on the selected activity
        const updateStyleForSelectedActivity = (activityId, state) => {
            let isSelected = false
            let featureActivityId = null
            const vectorLayers = [];
            map.value.getLayers().forEach((layer) => {
                if (layer instanceof Vector) {
                    vectorLayers.push(layer);
                }
            });

            if (activityId) lastOpenedActivityId.value = activityId

            // Logic for changing styles based on the selected activity
            vectorLayers.forEach((vectorLayer) => {
                const vectorSource = vectorLayer.getSource();
                vectorSource.forEachFeature((feature) => {
                    featureActivityId = feature.get("activityId");
                    isSelected = featureActivityId === activityId;

                    if (isSelected) {
                        // Apply the style for the selected activity
                        const newStyle = new Style({
                            image: new style.Circle({
                                radius: 22,
                                fill: new Fill({
                                    color: 'rgba(210, 10, 10, 1)',
                                }),
                                stroke: new Stroke({
                                    color: 'rgba(180, 0, 0, 0.8)',
                                    width: 2,
                                }),
                            }),
                            text: new style.Text({
                                text: feature.get("activityName"),
                                font: 'bold 15px Arial',
                                fill: new Fill({
                                    color: 'rgba(0, 0, 0, 1)',
                                }),
                                stroke: new Stroke({
                                    color: 'rgba(255, 255, 255, 1)',
                                    width: 4,
                                }),
                            }),
                        })

                        feature.setStyle(newStyle)

                    }

                    if (lastOpenedActivityId.value && state === "remove") {
                        featureActivityId = feature.get("activityId");
                        isSelected = featureActivityId === lastOpenedActivityId.value

                        if (isSelected) {
                            vectorSource.removeFeature(feature)
                            const activity = activities.value.find(activity => activity.id === lastOpenedActivityId.value)
                            const feat = mapStore.drawPointWithIcon(activity.longitude, activity.latitude, activity)

                            vectorSource.addFeature(feat)

                        }
                    }
                });
            });

        }

        return {
            map,
            mapStore,
            activityStore,
            vector,
            raster,
            activities,
        }
    },
}
</script>

<style>

.map {
    height: 100vh;
    width: 100vw;
}

.ol-attribution {
    position: absolute;
    right: 0;
    top: 30px;
    width: auto;
}

.ol-attribution li {
    list-style: none;
}


#popup-content {
    background-color: rgba(240, 240, 240, 1);
    padding: 20px;
    border-radius: 15px;
}

.ol-rotate {
    display: none;
}

.ol-zoom-in, .ol-zoom-out {
    background-color: rgba(240, 240, 240, 0.9);
    border-radius: 15px;
    margin: 2px;
    border: 1px solid #ccc;
    box-shadow: 0 1px 4px rgba(0, 0, 0, 0.3);
    color: #333;
    height: 40px;
    width: 40px;
    text-align: center;
    text-decoration: none;
    font-size: 1.5em;
}


.ol-zoom {
    position: absolute;
    right: 0;
    width: auto;
}

</style>
