<template>
    <v-container>
        <div style="height: 100vh;">
            <v-row>
                <v-col style="padding: 12vh 2vw;" cols="12">
                    <v-row>
                        <v-col cols="auto">
                            <h2>Statistiky užítavatele</h2>
                        </v-col>
                    </v-row>
                    <v-row>
                        <v-col cols="12" md="6" lg="4">
                            <v-row class="align-center">
                                <v-col cols="auto">
                                    <h3>Vytěžených stromů: </h3>
                                </v-col>
                                <v-col cols="4">
                                    <v-text-field
                                        v-model="userStats.harvested_trees"
                                        variant="solo"
                                        readonly
                                        hide-details
                                    >
                                    </v-text-field>
                                </v-col>
                            </v-row>
                        </v-col>
                        <v-col cols="12" md="6" lg="4">
                            <v-row class="align-center">
                                <v-col cols="auto">
                                    <h3>Odpracovaných hodin: </h3>
                                </v-col>
                                <v-col cols="4">
                                    <v-text-field
                                        v-model="userStats.number_of_worked_hours"
                                        variant="solo"
                                        readonly
                                        hide-details
                                    >

                                    </v-text-field>
                                </v-col>
                            </v-row>
                        </v-col>
                    </v-row>
                </v-col>
            </v-row>
        </div>
    </v-container>
</template>
<script setup>

import {useUserStore} from "@/store/UserStore";
import {useStatisticsStore} from "@/store/StatisticsStore";

const userStore = useUserStore()
import {onMounted} from "vue";
import {storeToRefs} from "pinia";

const name = 'UserStatistics'

const statisticsStore = useStatisticsStore()
const {userStats} = storeToRefs(statisticsStore)

onMounted(async () => {
    await statisticsStore.fetchStatisticsByUser()
})



</script>
<style scoped>

.v-container {
    max-width: 100vw;
    background-color: #fbfbfb;
}

.profile-photo {
    background-color: #eaeaea;
    height: 100vh;
}

.v-avatar {
    margin-top: 10vh;
}

</style>