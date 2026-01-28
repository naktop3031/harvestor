<template>
    <v-container>
        <v-row style="padding: 12vh 2vw; width: 100vw;" class="align-center">
            <v-col cols="auto">
                <h2>Uživatelé</h2>
            </v-col>
            <v-col v-if="isAdminOrManager()" cols="auto">
                <BasicBtn text="Spravovat uživatele" iconName="settings" @click="toKeycloak" primary/>
            </v-col>
            <v-col v-if="isAdminOrManager()" cols="11" md="5">
                <v-alert style="border-radius: 20px; border: 2px solid black;" color="white" type="info"> Pro úpravu oblastí, kliknite na tlačítko <b>"Spravovat uživatele"</b> </v-alert>
            </v-col>
            <div v-for="user in users" style="margin: 0 auto;">
                <v-card class="ma-3 pa-6">
                    <v-row class="align-baseline" >
                        <v-col class="pr-1" cols="auto">
                            <h2>{{user.firstName}}</h2>
                        </v-col>
                        <v-col class="pl-1" cols="auto">
                            <h2>{{user.lastName}}</h2>
                        </v-col>
                        <v-col cols="auto">
                            <i>{{user.email}}</i>
                        </v-col>
                    </v-row>
                    <v-row>
                        <v-col cols="auto">
                            <h3>Statistiky: </h3>
                        </v-col>
                    </v-row>
                        <div v-for="stat in statistics">
                            <v-row v-if="stat.keycloak_id === user.id">
                                <v-col cols="6">
                                    <v-row class="align-center">
                                        <v-col cols="auto">
                                            <h3>Vytěžených stromů: </h3>
                                        </v-col>
                                        <v-col cols="4">
                                            <v-text-field
                                                v-model="stat.harvested_trees"
                                                variant="solo"
                                                readonly
                                                hide-details
                                            >
                                            </v-text-field>
                                        </v-col>
                                    </v-row>
                                </v-col>
                                <v-col cols="6">
                                    <v-row class="align-center">
                                        <v-col cols="auto">
                                            <h3>Odpracovaných hodin: </h3>
                                        </v-col>
                                        <v-col cols="4">
                                            <v-text-field
                                                v-model="stat.number_of_worked_hours"
                                                variant="solo"
                                                readonly
                                                hide-details
                                            >

                                            </v-text-field>
                                        </v-col>
                                    </v-row>
                                </v-col>
                            </v-row>
                        </div>
                </v-card>
            </div>
        </v-row>

    </v-container>
</template>
<script setup>
import {onMounted} from "vue";
import {useUserStore} from "@/store/UserStore";
import {storeToRefs} from "pinia";
import {useStatisticsStore} from "@/store/StatisticsStore";
import Config from "@/config";
import BasicBtn from "@/components/BasicBtn.vue";
import {isAdminOrManager} from "@/main";

name = 'UserManagementView'

const userStore = useUserStore()
const { users } = storeToRefs(userStore)

const statisticsStore = useStatisticsStore()
const {statistics} = storeToRefs(statisticsStore)


const toKeycloak = () => {
    window.open(Config.secret.default.consoleURL + "#/realms/harvestor/users", '_blank')
}



onMounted(async () => {
    await statisticsStore.fetchStatistics()
    await userStore.fetchAllUsers()
})


</script>
<style scoped>

.v-container {
    max-width: 100vw;
    background-color: #fbfbfb;
}

.v-card {
    width: 80vw;
    border-radius: 8px;
}

@media only screen and (max-width: 992px) {
    .v-card {
        width: 90vw;
    }
}


</style>