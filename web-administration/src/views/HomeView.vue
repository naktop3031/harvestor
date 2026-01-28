<template>
    <div class="over-map">
        <CustomConfirmDialog
            v-if="showConfirmDialog"
            :model="showConfirmDialog"
            @yes="deleteActivities"
            @no="() => showConfirmDialog = false"
            title="Chete vymazať vybrané aktivity?"
            :yesPrimary="true"
            :yes="'Smazat'"
            yesColor="red"
            noColor="gray"
        >
        </CustomConfirmDialog>
        <v-dialog v-model="loadingLocation">
            <v-card>
                <v-card-text>Načítaní polohy...</v-card-text>
            </v-card>
        </v-dialog>
        <v-btn v-if="!showAllRecords" class="pa-0 menu-btn" @click="toggleShowRecordsCard()" ><span class="material-icons" style="font-size: 2em">signpost</span></v-btn>
        <v-row justify="start">
            <v-col cols="auto" class="pr-0 pb-0">
                <v-card class="record-card elevation-8" v-if="showAllRecords">
                    <AddRecordDialog v-if="showRecordDialog" @close="showRecordDialog = false" :showRecordDialog="showRecordDialog" @closeDialog="closeAddRecordDialog" />
                    <div v-if="!showRecordDialog">
                        <div class="sticky-section">
                            <v-row v-if="division" no-gutters justify="space-between">
                                <v-col cols="auto">
                                    <h2>{{division.name}}</h2>
                                </v-col>
                                <v-col cols="auto" class="pa-0">
                                    <span style="cursor: pointer; font-size: 2em;" @click="toggleShowRecordsCard()" class="material-icons mr-2">highlight_off</span>
                                </v-col>
                            </v-row>
                            <v-row justify="space-between" class="align-center" no-gutters>
                                <v-col cols="auto" class=" py-0">
                                    <h3 class="pa-0">Všechny aktivity</h3>
                                </v-col>
                                <v-col cols="auto" class="pr-2">
                                    <BasicBtn v-if="!loadingData && !selectedActivityId && isAdminOrManager()" @click="openAddRecordDialog" short-text="přidat" text="přidat aktivitu" icon-name="note_add" :primary="true"></BasicBtn>
                                </v-col>
                            </v-row>
                            <v-row>
                                <v-col class="pt-0" cols="4">
                                    <v-select
                                        v-model="filteredActivity"
                                        density="compact"
                                        variant="underlined"
                                        :items="getActivities()"
                                        hide-details
                                        label="Výběr položek"
                                        @change="filterActivities"
                                        clearable
                                    >
                                    </v-select>
                                </v-col>
                                <v-col class="pt-0" cols="4">
                                    <v-select
                                        v-model="sortedActivities"
                                        variant="underlined"
                                        density="compact"
                                        :items="filterList"
                                        hide-details
                                        @change="filterActivities"
                                        clearable
                                    >
                                        <template v-slot:label>
                                            <span class="material-icons">sort</span>
                                            <label>Řadit</label>
                                        </template>
                                    </v-select>
                                </v-col>
                                <v-col class="pt-0" cols="4">
                                    <v-select
                                        v-model="filteredState"
                                        density="compact"
                                        variant="underlined"
                                        label="Filtrovat"
                                        :items="getActivityStateList"
                                        hide-details
                                        @change="filterActivities"
                                        clearable
                                    >
                                        <template v-slot:label>
                                            <span class="material-icons">filter_alt</span>
                                            <label>Filtrovat</label>
                                        </template>
                                    </v-select>
                                </v-col>
                            </v-row>
                            <v-row no-gutters v-if="!loadingData && !selectedActivityId" class="align-center">
                                <v-col cols="auto pl-0 ml-n2">
                                    <v-checkbox
                                        class="pt-0 pl-0"
                                        hide-details
                                        label="Vybrat vše"
                                        @click="selectAllItems"
                                        v-model="selectedAllItems"
                                    >
                                    </v-checkbox>
                                </v-col>
                                <v-col class="ml-4" cols="auto">
                                    <BasicBtn @click="attemptToDelete" color="red" text="zmazat vybrané záznamy" short-text="zmazat" icon-name="delete" :primary="false" v-if="selectedItems.length > 0 && isAdminOrManager()" ></BasicBtn>
                                </v-col>
                            </v-row>
                        </div>

                        <v-row class="pt-6" v-if="loadingData " justify="center">
                            <v-progress-circular indeterminate></v-progress-circular>
                        </v-row>
                        <div v-else>
                            <ActivityComponent @openDetail="openActivityDetailDialog" />
                        </div>
                        <CustomAlert class="mx-4" :showAlert="showAlert" :warningText="warningText" :warningType="warningType" @close="onAlertClose" />
                    </div>
                </v-card>
            </v-col>
            <v-col v-if="showDetailDialog" cols="auto" class="pa-0">
                <DetailDialog @closeDetail="closeActivityDetailDialog"  />
            </v-col>
        </v-row>
    </div>
    <v-tooltip v-if="windowWidth > Config.breakpoints.sm" location="top" text="Moje aktuálni poloha">
        <template v-slot:activator="{ props }">
            <v-btn @click="getCurrentLocation" class="location-btn"><span class="material-icons">my_location</span></v-btn>
        </template>
    </v-tooltip>

    <MapComponent></MapComponent>
</template>

<script>
import MapComponent from "@/components/MapComponent.vue";
import ActivityComponent from "@/components/ActivityComponent.vue";
import {ref, onMounted, computed, watch, onBeforeMount} from 'vue'
import AddRecordDialog from "@/components/AddActivityDialog.vue";
import { useUserStore } from '@/store/UserStore'
import { useActivityStore } from "@/store/ActivityStore";
import {storeToRefs} from "pinia";
import BasicBtn from "@/components/BasicBtn.vue";
import CustomAlert from "@/components/CustomAlert.vue";
import DetailDialog from "@/components/DetailDialog.vue";
import Config from "@/config";
import CustomConfirmDialog from "@/components/CustomConfirmDialog.vue";
import {useMapStore} from "@/store/MapStore";
import {Vector} from "ol/layer";
import {isAdminOrManager, keycloak} from "@/main";
import * as proj from "ol/proj";
import {useRoute} from "vue-router";
import {useDivisionsStore} from "@/store/DivisionsStore";


export default {
    name: 'HomeView',
    computed: {
        Config() {
            return Config
        }
    },

    components: {
        AddRecordDialog,
        MapComponent,
        ActivityComponent,
        BasicBtn,
        CustomAlert,
        DetailDialog,
        CustomConfirmDialog
    },

    setup() {
        const showAllRecords = ref(true);
        let loadingData = ref(false);
        const showRecordDialog = ref(false);
        const filterList = ref(['A-Z', 'Z-A', 'Nejnovější', 'Nejstarší'])
        const warningType = ref("success")
        const warningText = ref("")
        const showAlert = ref(false)
        const detailActivity = ref(null)
        const showConfirmDialog = ref(false)
        const windowWidth = ref(window.innerWidth)
        const loadingLocation = ref(false)

        const filteredActivity = ref(null)
        const sortedActivities = ref(null)
        const filteredState = ref(null)

        const showDetailDialog = ref(false)

        const route = useRoute()

        const mapStore = useMapStore()
        let { map, vector, raster, clickedDetailId } = storeToRefs(mapStore)

        const divisionStore = useDivisionsStore()
        const {divisionId, division} = storeToRefs(divisionStore)

        const activityStore = useActivityStore()
        const { activities, selectedItems, selectedActivityId, editingActivity, filteredActivities} = storeToRefs(activityStore)


        const toggleShowRecordsCard = () => {
            showAllRecords.value = !showAllRecords.value
            showDetailDialog.value = false
            selectedActivityId.value = ""
            editingActivity.value = ""
        }

        const getActivityStateList = computed(() => {
            let states = []
            filteredActivities.value.map(filteredActivity => {
                if (states.length === 0) {
                    states.push(filteredActivity.state)
                } else {
                    let stateFound = false
                    states.map(state => {
                        if (state === filteredActivity.state) {
                            stateFound = true
                        }
                    })
                    if (!stateFound) {
                        states.push(filteredActivity.state)
                    }
                }
            })

            return states
        })


        const getCurrentLocation = () => {
            if (navigator.geolocation) {
                loadingLocation.value = true
                navigator.geolocation.getCurrentPosition(
                    async (position) => {
                        // Update the map view center with the user's location
                        const userLocation = [position.coords.longitude, position.coords.latitude];
                        await map.value.getView().setCenter(proj.fromLonLat(userLocation))
                    },
                    (error) => {
                        console.error('Error getting user location:', error);
                    }
                );
                loadingLocation.value = false
            } else {
                console.error('Geolocation is not supported by this browser.');
            }
        }


        const filterActivities = computed(() => {
            activityStore.filteredActivities = activities.value
            if (filteredActivity.value !== null && filteredState.value !== null) {
                activityStore.filteredActivities = activityStore.activities.filter(activity => activity.id === filteredActivity.value && activity.state === filteredState.value)
                activityStore.filteredActivities = activityStore.activities.filter(activity => activity.id === filteredActivity.value)
            } else if (filteredActivity.value !== null) {
                activityStore.filteredActivities = activityStore.activities.filter(activity => activity.id === filteredActivity.value)
            } else if (filteredState.value !== null) {
                activityStore.filteredActivities = activityStore.activities.filter(activity => activity.state === filteredState.value)
            }

            if (sortedActivities.value === 'A-Z') {
                activityStore.filteredActivities = activityStore.filteredActivities.sort((a, b) => (a.title > b.title) ? 1 : -1)
            } else if (sortedActivities.value === 'Z-A') {
                activityStore.filteredActivities = activityStore.filteredActivities.sort((a, b) => (a.title < b.title) ? 1 : -1)
            } else if (sortedActivities.value === 'Nejnovější') {
                activityStore.filteredActivities = activityStore.filteredActivities.sort((a, b) => (a.time < b.time) ? 1 : -1)
            } else if (sortedActivities.value === 'Nejstarší') {
                activityStore.filteredActivities = activityStore.filteredActivities.sort((a, b) => (a.time > b.time) ? 1 : -1)
            }

            try {
                closeActivityDetailDialog()
                deleteAllActivitiesFromMap()
                mapStore.drawPointsForActivities(activityStore.filteredActivities)
            } catch (e) {
            }


        })


        const deleteAllActivitiesFromMap = () => {
            if (map.value && map.value.getLayers().getLength() > 0) {
                map.value.getLayers().forEach(layer => {
                    if (layer instanceof Vector) {
                        const vectorSource = layer.getSource();

                        vectorSource.forEachFeature(feature => {
                            vectorSource.removeFeature(feature)
                        });

                    }
                });
            }
        }



        onMounted(async () => {

            if (route.params.activityId) {
                showDetailDialog.value = true
            }

            window.addEventListener('resize', () => {
                windowWidth.value = window.innerWidth
            })

        })

        watch(clickedDetailId, (newVal) => {
            if (newVal) {
                selectedActivityId.value = newVal
                showDetailDialog.value = true
                mapStore.recenterToLocalityRight(window.innerWidth, activityStore.getActivityById(newVal).longitude, activityStore.getActivityById(newVal).latitude)
            }
        })

        watch(selectedActivityId, (newVal) => {
            if (newVal) {
                showDetailDialog.value = true
                mapStore.recenterToLocalityRight(window.innerWidth, activityStore.getActivityById(newVal).longitude, activityStore.getActivityById(newVal).latitude)
            }
        })

        const openAddRecordDialog = () => {
            showRecordDialog.value = true
        }

        const closeAddRecordDialog = () => {
            showRecordDialog.value = false
        }

        const openActivityDetailDialog = () => {
            if (window.innerWidth < Config.breakpoints.md) {
                showAllRecords.value = false
            }
            showDetailDialog.value = true
        }

        const closeActivityDetailDialog = () => {
            if (window.innerWidth < Config.breakpoints.md) {
                showAllRecords.value = true
            }
            showDetailDialog.value = false
            selectedActivityId.value = ""

        }

        const getActivities = () => {
            if (activities.value) {
                return activities.value.map(activity => ({
                        title: activity.title,
                        value: activity.id
                    })
                )
            }
        }

        const selectedAllItems = computed( () => {
            return (selectedItems.value.length === filteredActivities.value.length)
        })

        const selectAllItems = () => {
            if (selectedItems.value.length === filteredActivities.value.length) {
                selectedItems.value = []
            } else {
                selectedItems.value = filteredActivities.value.map((activity) => {
                    if (activity.id) {
                        return activity.id
                    } else if (activity._id) {
                        return activity._id
                    }
                })
            }
        }

        const onAlertClose = (newShowAlertValue) => {
            showAlert.value = newShowAlertValue;
        }


        const attemptToDelete = () => {
            showConfirmDialog.value = true
        }

        const deleteActivities = async () => {

            map.value.getLayers().forEach(layer => {
                if (layer instanceof Vector) {
                    const vectorSource = layer.getSource();
                    const featuresToRemove = [];

                    vectorSource.forEachFeature(feature => {
                        selectedItems.value.map(async (activityId) => {
                            if (selectedActivityId.value === activityId && showDetailDialog.value) {
                                showDetailDialog.value = false;
                            }
                            if (feature.get('activityId') === activityId) {
                                featuresToRemove.push(feature);
                            }

                        });

                    });

                    selectedItems.value.map(async item => {
                        const response = await activityStore.deleteActivity(item)
                    })

                    // Remove the features after the loop
                    featuresToRemove.forEach(feature => {
                        vectorSource.removeFeature(feature);
                    });
                }
            });

            const divisionResponse = await divisionStore.editDivision(division.value)
            let errorWhileProcessing = false
            selectedItems.value.map(async (activityId) => {
                if (selectedActivityId.value === activityId && showDetailDialog.value) {
                    showDetailDialog.value = false
                }
                const response = await activityStore.deleteActivity(activityId)
            })
            showConfirmDialog.value = false

            if (!errorWhileProcessing) {
                warningType.value = "success"
                warningText.value = "Aktivity úspěšne smazány"
            } else {
                warningType.value = "error"
                warningText.value = "Při mazání aktivit došlo k chybě"
            }
            showAlert.value = true
        }

        return {
            showAllRecords,
            getActivities,
            getActivityStateList,
            filterList,
            loadingData,
            toggleShowRecordsCard,
            openAddRecordDialog,
            closeAddRecordDialog,
            showRecordDialog,
            selectedItems,
            selectAllItems,
            selectedAllItems,
            deleteActivities,
            showAlert,
            warningType,
            warningText,
            onAlertClose,
            openActivityDetailDialog,
            closeActivityDetailDialog,
            showDetailDialog,
            detailActivity,
            selectedActivityId,
            attemptToDelete,
            showConfirmDialog,
            windowWidth,
            isAdminOrManager,
            getCurrentLocation,
            loadingLocation,
            division,
            filteredActivity, filteredState, sortedActivities,
            filterActivities
        };
    }
};
</script>
<style scoped>
.menu-btn {
    position: relative;
    top: 40px;
    border-radius: 0 25px 25px 0 !important;
    min-width: 55px !important;
    height: 5vh;
}

.v-container {
    padding-top: 0;
}

.over-map {
    position: absolute;
    top: 7vh;
    z-index: 9 !important;
}

.record-card {
    width: 42vw;
    max-width: 550px;
    min-width: 400px;
    margin-top: 5.3vh;
    background-color: #F7F7F5;
    border-radius: 0 25px 0 0;
    height: 87.7vh;
    overflow-y: scroll;
    z-index: 11 !important;
}

.record-btn {
    background-color: rgba(0,0,0,0.1);
    border: 2px solid black;
    border-radius: 25px;
}

.sticky-section {
    position: sticky;
    top: 0;
    z-index: 1;
    background: linear-gradient(180deg, rgba(247,247,245,1) 90%, rgba(247,247,245,0) 100%);
    padding: 20px;
}

.location-btn {
    position: absolute;
    bottom: 18vh;
    right: 1vw;
    border-radius: 25px;
    background-color: #F7F7F5;
    z-index: 12 !important;
    padding: 0 !important;
}

@media only screen and (max-width: 600px) {
    .record-card {
        padding-top: 0;
        width: 100vw;
        border-radius: 0;
        min-width: 100%;
    }

}

</style>
