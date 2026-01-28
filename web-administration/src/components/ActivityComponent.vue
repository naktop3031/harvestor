<template>
    <div class="mt-n6">
        <div v-if="filteredActivities.length === 0">
            <v-row justify="center">
                <v-col cols="auto">
                    <h3>Žádné záznamy nebyly nalezeny</h3>
                </v-col>
            </v-row>
        </div>
        <div v-for="activity in filteredActivities" :key="activity.id">
            <v-lazy
                transition="fade-transition"
            >
                <v-row :class="selectedActivityId === activity.id ? 'hovered activity align-center' : !editingActivity ? 'clickable-detail activity align-center' : 'activity align-center'">
                    <v-col class="pa-1 mr-3 " cols="1">
                        <v-checkbox
                            v-if="!editingActivity && isAdminOrManager() && !selectedActivityId"
                            v-model="selectedItems"
                            :value="activity.id ? activity.id : activity._id"
                            hide-details
                        >
                        </v-checkbox>
                    </v-col>

                    <v-col @click="shouldOpenDetailDialog(activity)" class="py-0">
                        <v-row>
                            <v-col>
                                <v-row v-if="isAdminOrManager()" justify="start" class="align-center">
                                    <v-col cols="auto" class="pa-0 px-1">
                                        <h3> {{activity.title}}</h3>
                                    </v-col>
                                    <v-col v-if="activity.user" cols="auto" class="pl-0">
                                        <h3> {{activity.user ? ' - ' : ''}}  {{(activity.user && activity.user.firstName) ? activity.user.firstName : ''}} {{(activity.user && activity.user.lastName) ? activity.user.lastName : ''}}</h3>
                                    </v-col>
                                </v-row>
                                <v-row v-else justify="start" justify-lg="space-between">
                                    <v-col cols="auto" class="pa-0 px-1">
                                        <h3> {{activity.title}}</h3>
                                    </v-col>
                                </v-row>
                                <v-row class="align-center" justify="start">
                                    <v-col cols="auto" class="badge">
                                        <span class="material-icons badge-icon">calendar_month</span>
                                        <p> {{activity.time}} </p>
                                    </v-col>
                                    <v-col v-if="activity.wood && activity.wood.type" cols="auto" class="badge">
                                        <span class="material-icons badge-icon">forest</span>
                                        <p>{{activity.wood.type}}</p>
                                    </v-col>
                                    <v-col v-if="activity.wood && activity.wood.amount" cols="auto" class="badge">
                                        <span class="material-icons badge-icon">nature</span>
                                        <p>{{activity.wood.amount}}</p>
                                    </v-col>
                                    <v-col v-if="activity.wood && activity.wood.average_length" cols="auto" class="badge">
                                        <span class="material-icons badge-icon">straighten</span>
                                        <p>{{activity.wood.average_length}}</p>
                                    </v-col>
                                </v-row>
                            </v-col>
                            <v-col v-if="activity.state === 'Připravená'" class="px-5" cols="auto">
                                <span class="material-icons" style="color: gray;">work_history</span>
                            </v-col>
                            <v-col v-else-if="activity.state === 'V procesu'" class="px-5" cols="auto">
                                <span class="material-icons" style="color: orange;">loop</span>
                            </v-col>
                            <v-col v-else class="px-5" cols="auto">
                                <span class="material-icons" style="color: green;">task_alt</span>
                            </v-col>
                        </v-row>
                    </v-col>
                </v-row>
            </v-lazy>
        </div>
        <CustomAlert class="mx-4" :showAlert="showAlert" :warningText="warningText" :warningType="warningType" />
    </div>
</template>
<script>

import axios from "axios";
import {onMounted, ref} from "vue";
import {useUserStore} from "@/store/UserStore";
import {useActivityStore} from "@/store/ActivityStore";
import {storeToRefs} from "pinia";
import CustomAlert from "@/components/CustomAlert.vue";
import {useMapStore} from "@/store/MapStore";
import {useDivisionsStore} from "@/store/DivisionsStore";
import {isAdminOrManager, keycloak} from "@/main";
import get from "axios";


export default {
    name: 'ActivityComponent',

    components: {
        CustomAlert
    },

    setup(props, {emit}) {
        const userStore = useUserStore()
        const {users, userToken, getUsers} = storeToRefs(userStore)
        const activityStore = useActivityStore()
        const {
            activities,
            divisionActivities,
            activity,
            selectedItems,
            selectedActivityId,
            editingActivity,
            filteredActivities,
        } = storeToRefs(activityStore)

        const divisionsStore = useDivisionsStore()
        const {division} = storeToRefs(divisionsStore)

        onMounted(async () => {
            if (isAdminOrManager()) {
                await activityStore.fetchAllActivities(division.value.id)
                await userStore.fetchAllUsers()
                filteredActivities.value.map((activity) => {
                    activity.user = users.value.find(user => user.id === activity.user_id)
                })

            } else {
                filteredActivities.value = filteredActivities.value.filter(activity => activity.user_id === userToken.value.sub )
            }

        })



        const mapStore = useMapStore()
        let {map, vector, raster} = storeToRefs(mapStore)

        const showDetailDialog = ref(false)
        const showAlert = ref(false)
        const warningText = ref('')
        const warningType = ref('')

        const openDetailCard = (id) => {
            mapStore.recenterToLocalityRight(window.innerWidth, activityStore.getActivityById(id).longitude, activityStore.getActivityById(id).latitude)
            selectedActivityId.value = id
            emit('openDetail')
        }

        const showEditWarning = () => {
            warningType.value = "warning"
            warningText.value = "Nejdříve musíte uložit nebo zahodit změny"
            showAlert.value = true
            setTimeout(() => {
                showAlert.value = false
            }, 3000)
        }

        const shouldOpenDetailDialog = (activity) => {
            if (!editingActivity.value) {
                openDetailCard(activity.id ? activity.id : activity._id)
            } else {
                showEditWarning()
            }
        }


        return {
            activities,
            selectedItems,
            openDetailCard,
            showDetailDialog,
            selectedActivityId,
            editingActivity,
            showEditWarning,
            showAlert,
            warningType,
            warningText,
            shouldOpenDetailDialog,
            isAdminOrManager,
            divisionActivities,
            filteredActivities
        }
    },

}
</script>
<style scoped>
    .badge {
        background-color: #D9D9D9;
        border-radius: 20px;
        padding: 4px 10px;
        display: flex;
        align-items: center;
        margin: 5px;
    }

    .badge-icon {
        display: flex;
        align-items: center;
        font-size: 0.99em;
        margin-right: 5px;
    }

    .ellipsis {
        overflow: hidden !important;
        text-overflow: ellipsis !important;
        white-space: nowrap !important;
    }

    .activity {
        margin-top: 10px;
        padding: 20px 15px 15px 20px;
        border-bottom: 1px solid #dcdcdc;
    }

    .clickable-detail:hover {
        background-color: #dcdcdc;
        cursor: pointer;
    }

    .hovered {
        background-color: #d2d2d2;
    }

</style>