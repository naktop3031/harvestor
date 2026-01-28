<template>
    <div class="set-up">
        <v-row class="align-center">
            <v-col cols="auto">
                <h1>Pracovní oblasti</h1>
            </v-col>
            <v-col v-if="isAdminOrManager()" cols="auto">
                <BasicBtn text="Správa oblastí" iconName="settings" @click="router.push({name: 'DivisionManagementView'})" primary/>
            </v-col>
            <v-col v-if="isAdminOrManager()" cols="11" md="5">
                <v-alert style="border-radius: 20px; border: 2px solid black;" color="white" type="info"> Pro úpravu oblastí, kliknite na <b>"Správa Oblastí"</b> </v-alert>
            </v-col>
        </v-row>
        <v-row v-if="divisions.length === 0">
            Nejsou zde žádné oblasti
        </v-row>
        <v-row v-if="!addingDivision">
            <div v-for="division in divisions" :key="division.id">
                <v-col cols="auto">
                    <v-card @click="selectedDivision(division)" class="pa-6 division-card">
                        <v-row>
                            <v-col cols="auto">
                                <h2>{{division.name}}</h2>
                            </v-col>
                        </v-row>
                        <hr>
                        <v-row>
                            <v-col cols="10">
                                <p>{{division.description}}</p>
                            </v-col>
                        </v-row>
                    </v-card>
                </v-col>
            </div>
        </v-row>

    </div>
</template>
<script setup>
import {useDivisionsStore} from "@/store/DivisionsStore";
import {useUserStore} from "@/store/UserStore";
import {storeToRefs} from "pinia";
import {isAdminOrManager, keycloak} from "@/main";
import {useRouter} from "vue-router";
import BasicBtn from "@/components/BasicBtn.vue";
import {ref} from "vue";

name = 'DivisionsView'

const router = useRouter()

const divisionsStore = useDivisionsStore()
const {divisions, division, divisionId, preparedDivision} = storeToRefs(divisionsStore)

const userStore = useUserStore()
const {userToken} = storeToRefs(userStore)

const selectedDivision = (division) => {
    divisionId.value = division.id
    divisionsStore.division = {...division}
    router.push({name: 'HomeView'})
}

if (isAdminOrManager()) {
    divisionsStore.fetchDivisions()
} else {
    divisionsStore.fetchDivisionsByUser(userToken.value.sub)
}


</script>
<style scoped>
.set-up {
    position: absolute;
    left: 2vw;
    top: 10vh;
    width: 100%;
}

.division-card {
    background-color: #eaeaea;
    width: 45vw;
    min-height: 20vh;
    margin: 1vh 1vw;
    border-radius: 8px;
}

hr {
    border: 1px solid black;
    width: 100%;
}


@media only screen and (max-width: 768px) {
    .set-up {
        position: absolute;
        left: 2vw;
        top: 10vh;
    }

    .division-card {
        background-color: #eaeaea;
        width: 90vw;
        min-height: 20vh;
        margin: 1vh 1vw;
        border-radius: 8px;
    }

    hr {
        border: 1px solid black;
        width: 100%;
    }
}
</style>