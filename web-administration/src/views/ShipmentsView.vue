<template>
    <div class="start-div">
        <v-card class="pa-8 main-card">
            <v-row v-if="shipping">
                <v-col cols="12" md="6">
                    <v-row>
                        <v-col>
                            <h2>Informace o dodávce</h2>
                        </v-col>
                    </v-row>
                    <v-row>
                        <v-col cols="auto" class="pb-0">
                            <h3>Nadpis dodávky</h3>
                        </v-col>
                        <v-col cols="auto">
                            <v-card class="pa-3 py-2 card-radius">
                                <p>{{shipping.title}}</p>
                            </v-card>
                        </v-col>
                    </v-row>
                    <v-row>
                        <v-col cols="auto" class="pb-0">
                            <h3>Poznámky k dodávce</h3>
                        </v-col>
                        <v-col cols="auto">
                            <v-card class="pa-3 py-2 card-radius">
                                <p>{{shipping.text}}</p>
                            </v-card>
                        </v-col>
                    </v-row>
                    <v-row class="align-center pb-0">
                        <v-col class="pb-0 pr-0" cols="auto">
                            <h3>Lokace vyzvednutí</h3>
                        </v-col>
                        <v-col cols="auto" class="pb-0">
                            <v-card style="width: auto !important;" class="pa-3 py-2 card-radius">
                                <v-col class="pb-1" cols="auto">
                                    <p>Longitude: {{shipping.longitude_start}}</p>
                                </v-col>
                                <v-col class="pt-1" cols="auto">
                                    <p>Latitude: {{shipping.latitude_start}}</p>
                                </v-col>
                            </v-card>
                        </v-col>
                    </v-row>
                    <v-row class="align-center pb-0">
                        <v-col class="pb-0 pr-0" cols="auto">
                            <h3>Lokace dovozu</h3>
                        </v-col>
                        <v-col cols="auto" class="pb-0">
                            <v-card style="width: auto !important;" class="pa-3 py-2 card-radius">
                                <v-col class="pb-1" cols="auto">
                                    <p>Longitude: {{shipping.longitude_end}}</p>
                                </v-col>
                                <v-col class="pt-1" cols="auto">
                                    <p>Latitude: {{shipping.latitude_end}}</p>
                                </v-col>
                            </v-card>
                        </v-col>
                    </v-row>
                    <v-row>
                        <v-col cols="auto" class="pb-0">
                            <h3>Stav dodávky</h3>
                        </v-col>
                        <v-col cols="auto">
                            <v-card class="pa-3 py-2 card-radius">
                                <p>{{shipping.state}}</p>
                            </v-card>
                        </v-col>
                    </v-row>
                </v-col>
                <v-col cols="12" md="6" style="border-left: 2px solid #d2d2d2;">
                    <v-row>
                        <v-col>
                            <h2>Dodatečné informace o aktivitě</h2>
                        </v-col>
                    </v-row>
                    <v-row>
                        <v-col cols="auto" class="pb-0">
                            <h3>Název</h3>
                        </v-col>
                        <v-col cols="auto">
                            <v-card class="pa-3 py-2 card-radius">
                                <p>{{activity.title}}</p>
                            </v-card>
                        </v-col>
                    </v-row>
                    <v-row class="align-center">
                        <v-col class="pr-0" cols="auto">
                            <h3>Stav</h3>
                        </v-col>
                        <v-col cols="auto">
                            <v-card class="pa-3 py-2 card-radius">
                                <p>{{activity.state}}</p>
                            </v-card>
                        </v-col>
                    </v-row>
                    <v-row class="align-center pb-0">
                        <v-col class="pb-0 pr-0" cols="auto">
                            <h3>Lokace</h3>
                        </v-col>
                        <v-col cols="auto" class="pb-0">
                            <v-card style="width: auto !important;" class="pa-3 py-2 card-radius">
                                <v-col class="pb-1" cols="auto">
                                    <p>Longitude: {{activity.longitude}}</p>
                                </v-col>
                                <v-col class="pt-1" cols="auto">
                                    <p>Latitude: {{activity.latitude}}</p>
                                </v-col>
                            </v-card>
                        </v-col>
                    </v-row>
                    <div v-if="(activity.wood && (activity.wood.amount && activity.wood.average_length && activity.wood.type && activity.wood.quality))" class="wood-style card-radius">
                        <v-row justify="start" class="align-center pb-0">
                            <v-col class="pb-0">
                                <h2 style="text-transform: uppercase;">Informace o dřevě</h2>
                            </v-col>
                        </v-row>
                        <v-row>
                            <v-col v-if="activity.wood.amount" cols="auto">
                                <v-row class="align-center">
                                    <v-col cols="auto" class="pr-0">
                                        <h3>Počet kusů</h3>
                                    </v-col>
                                    <v-col cols="auto">
                                        <v-card class="pa-3 py-2 card-radius">
                                            <p>{{activity.wood.amount}}</p>
                                        </v-card>
                                    </v-col>
                                </v-row>
                            </v-col>
                            <v-col v-if="activity.wood.type " cols="auto">
                                <v-row class="align-center">
                                    <v-col cols="auto" class="pr-0">
                                        <h3>Typ</h3>
                                    </v-col>
                                    <v-col cols="auto">
                                        <v-card class="pa-3 py-2 card-radius">
                                            <p>{{activity.wood.type}}</p>
                                        </v-card>
                                    </v-col>
                                </v-row>
                            </v-col>
                            <v-col v-if="activity.wood.average_length" cols="auto">
                                <v-row class="align-center">
                                    <v-col cols="auto" class="pr-0">
                                        <h3>Průmerná délka</h3>
                                    </v-col>
                                    <v-col cols="auto">
                                        <v-card class="pa-3 py-2 card-radius">
                                            <p>{{activity.wood.average_length}}</p>
                                        </v-card>
                                    </v-col>
                                </v-row>
                            </v-col>
                            <v-col v-if="activity.wood.quality" cols="auto">
                                <v-row class="align-center">
                                    <v-col cols="auto" class="pr-0">
                                        <h3>Kvalita</h3>
                                    </v-col>
                                    <v-col cols="auto">
                                        <v-card class="pa-3 py-2 card-radius">
                                            <p>{{activity.wood.quality}}</p>
                                        </v-card>
                                    </v-col>
                                </v-row>
                            </v-col>
                        </v-row>
                    </div>
                </v-col>
            </v-row>
        </v-card>

        <v-card class="map-card">
            <div ref="map" @click="addsPoint" class="map"></div>
            <div id="popup" class="ol-popup">
                <a href="#" id="popup-closer" class="ol-popup-closer"></a>
                <div id="popup-content"></div>
            </div>
        </v-card>

    </div>
</template>

<script>
import {useShippingsStore} from "@/store/ShippingStore";
import {useActivityStore} from "@/store/ActivityStore";
import {mapStores, storeToRefs} from "pinia";
import {createRouter as vectorLayers, useRoute} from "vue-router";
import {onMounted, ref} from "vue";
import View from 'ol/View.js';
import TileLayer from "ol/layer/Tile";
import * as proj from "ol/proj";
import {OSM} from "ol/source.js";
import Map from 'ol/Map.js';
import Config from "@/config";
import {Vector} from "ol/layer";
import {Fill, Icon, Stroke, Style} from "ol/style";
import {Feature} from "ol";
import {Point} from "ol/geom";
import VectorSource from "ol/source/Vector";
import VectorLayer from "ol/layer/Vector";
import * as style from "ol/style";
import {fromLonLat} from "ol/proj";


export default {
    name: 'ShipmentsView',

    computed: {
        ...mapStores(useShippingsStore),
        ...mapStores(useActivityStore),
    },

    data() {
        return {
            shipping: null,
            shippmentMap: null
        }
    },

    async created() {
        this.shipping = await this.shippingsStore.fetchShippingById(this.$route.params.id)
        await this.activityStore.fetchActivityByIdWithoutDivision(this.shippingsStore.shipping.activity_id)


        // drawing start icon
        if (this.shipping) {
            const markerStyle = new Style({
                image: new Icon({
                    anchor: [0.5,13],
                    anchorXUnits: 'fraction',
                    anchorYUnits: 'pixels',
                    src: "../src/assets/images/startIcon.png", // Provide the path to your icon image
                    scale: 1.5,
                }),
                text: new style.Text({
                    text: 'Start',
                    font: '15px Arial',
                    offsetY: 20,
                    fill: new Fill({
                        color: '#000000',
                    }),
                    stroke: new Stroke({
                        color: '#FFFFFF',
                        width: 2,
                    }),
                }),
            })

            const activityFeature = new Feature({
                geometry: new Point(proj.fromLonLat([this.shipping.longitude_start, this.shipping.latitude_start])),
            })


            // Customize the style for the Point feature
            activityFeature.setStyle(markerStyle)

            // Create a new VectorLayer for the Point feature
            const activityLayer = new VectorLayer({
                source: new VectorSource({
                    features: [activityFeature], // Add the new Point feature here
                }),
            })

            this.shippmentMap.addLayer(activityLayer)

        }

        // drawing start icon
        if (this.shipping) {
            const markerStyle = new Style({
                image: new Icon({
                    anchor: [0.5,13],
                    anchorXUnits: 'fraction',
                    anchorYUnits: 'pixels',
                    src: "../src/assets/images/finishIcon.png", // Provide the path to your icon image
                    scale: 1.5,
                }),
                text: new style.Text({
                    text: 'Konec',
                    font: '15px Arial',
                    offsetY: 20,
                    fill: new Fill({
                        color: '#000000',
                    }),
                    stroke: new Stroke({
                        color: '#FFFFFF',
                        width: 2,
                    }),
                }),
            })

            const activityFeature = new Feature({
                geometry: new Point(proj.fromLonLat([this.shipping.longitude_end, this.shipping.latitude_end])),
            })


            // Customize the style for the Point feature
            activityFeature.setStyle(markerStyle)

            // Create a new VectorLayer for the Point feature
            const activityLayer = new VectorLayer({
                source: new VectorSource({
                    features: [activityFeature], // Add the new Point feature here
                }),
            })

            this.shippmentMap.addLayer(activityLayer)

            this.shippmentMap.getView().animate({
                center: fromLonLat([this.shipping.longitude_start, this.shipping.latitude_start]),
                duration: 100,
            })

        }
    },

    mounted() {
        // Create a new map object
         this.shippmentMap = new Map({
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



    },


    setup() {
        const shippingsStore = useShippingsStore()
        const {shipping} = storeToRefs(shippingsStore)

        const editingShipment = ref(false)

        const activityStore = useActivityStore()
        const {activity} = storeToRefs(activityStore)

        const route = useRoute()


        onMounted(async () => {
            // await shippingsStore.fetchShippingById(route.params.id)
            // await activityStore.fetchActivityByIdWithoutDivision(shipping.value.activity_id)
        })

        return {
            shipping,
            activity
        }
    }
}




</script>
<style scoped>

.start-div {
    padding: 10vh 2vw 2vh 2vw;
    min-height: 100vh;
    background-color: #d2d2d2;
}

.map {
    height: 40vh;
    width: 100vw;
}

.map-card {
    margin-top: 2vh;
    border-radius: 8px;
    height: 40vh;
}

.main-card {
    max-height: 40vh;
    border-radius: 8px;
    overflow: auto;
}

</style>