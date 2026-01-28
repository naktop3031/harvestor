<template>
    <div class="start-div">
        <CustomConfirmDialog
            v-if="showDeleteDialog"
            :model="showDeleteDialog"
            @yes="deleteDivision()"
            @no="() => showDeleteDialog = false"
            title="Chcete smazat oblast?"
            :yesPrimary="true"
            :yes="'Smazat'"
            yesColor="red"
            noColor="gray"
        >
        </CustomConfirmDialog>
        <v-row class="align-center">
            <v-col cols="auto">
                <h1>Správa všech oblastí</h1>
            </v-col>
            <v-col v-if="isAdminOrManager() && !addingDivision">
                <BasicBtn text="Přidat oblast" short-text="Přidat" iconName="add" @click="() => addingDivision = true" primary/>
            </v-col>
        </v-row>
        <v-row @click="selectedDivision(division)" v-if="!addingDivision" class="division-class align-center" justify="space-between" v-for="division in divisions">
            <v-col cols="9">
                <v-row class="align-center">
                    <v-col v-if="editingDivision?.id === division.id">
                        <v-text-field
                            v-model="division.name"
                            variant="underlined"
                            hide-details
                            label="Název oblasti*"
                            required
                        >
                        </v-text-field>
                    </v-col>
                    <v-col v-else cols="auto">
                        <h2>{{division.name}}</h2>
                    </v-col>
                    <v-col style="border-left: 1px solid black;" v-if="!isAdminOrManager() && division.description">
                        <p>{{division.description}}</p>
                    </v-col>
                    <v-col v-if="editingDivision?.id === division.id" cols="4">
                        <v-select
                            title="Vyberte uživatele"
                            multiple
                            v-model="division.list_id_users"
                            :items="getUsersForSelect()"
                            variant="underlined"
                            label="Uživatelé"
                        >
                        </v-select>
                    </v-col>
                    <v-col v-else cols="auto">
                        <v-row no-gutters>
                            <v-col v-if="findUser(division).length !== 0" cols="auto">
                                <h3 style="font-weight: 400;">Uživatelé</h3>
                            </v-col>
                        </v-row>
                        <v-row v-if="findUser(division).length !== 0" no-gutters>
                            <v-col cols="auto">
                                <v-card class="pa-2 smaller-cards">
                                    <v-list lines="one">
                                        <v-list-item
                                            v-for="(user, index) in findUser(division)"
                                            :key="user.id"
                                            :title="user.firstName + ' ' + user.lastName"
                                            :subtitle="user.email"
                                            :prepend-avatar="`https://randomuser.me/api/portraits/men/${index}.jpg`"
                                        ></v-list-item>
                                    </v-list>
                                </v-card>
                            </v-col>
                        </v-row>
                    </v-col>
                    <v-col cols="auto">
                        <v-row no-gutters>
                            <v-col v-if="getActivitiesForDivision(division).length !== 0"  cols="auto">
                                <h3 style="font-weight: 400;">Aktivity</h3>
                            </v-col>
                        </v-row>
                        <v-row v-if="getActivitiesForDivision(division).length !== 0" no-gutters>
                            <v-col cols="auto">
                                <v-card class="pa-4 smaller-cards">
                                    <div v-for="activity in getActivitiesForDivision(division)">
                                        <v-row no-gutters>
                                            <v-col cols="auto">
                                                <h3 style="font-weight: 500;">{{activity.title}}</h3>
                                            </v-col>
                                        </v-row>
                                    </div>
                                </v-card>
                            </v-col>
                        </v-row>
                    </v-col>

                </v-row>
            </v-col>
            <v-col cols="auto">
                <v-row v-if="isAdminOrManager()" class="align-center" justify="center">
                    <v-col class="px-0" cols="auto">
                        <v-row v-if="!editingDivision || editingDivision?.id !== division.id">
                            <v-col cols="auto">
                                <BasicBtn @click="startEditing(division)" icon-name="edit" primary></BasicBtn>
                            </v-col>
                        </v-row>
                        <v-row v-else-if="editingDivision?.id === division.id">
                            <v-col cols="auto">
                                <BasicBtn v-if="editingDivision" @click="editDivision(division)" icon-name="save" :text="editingDivision ? 'Uložit' : ''" primary></BasicBtn>
                            </v-col>
                        </v-row>
                        <v-row v-if="editingDivision && editingDivision?.id === division.id">
                            <v-col cols="auto">
                                <BasicBtn @click="resetDivision" icon-name="cancel" :text="editingDivision ? 'Zrušit' : ''" :primary="false"></BasicBtn>
                            </v-col>
                        </v-row>
                    </v-col>
                    <v-col class="px-0" cols="auto">
                        <v-btn @click="attemptToDeleteDivision(division)" style="border-radius: 20px;" variant="text"><span class="material-icons">delete</span></v-btn>
                    </v-col>
                </v-row>
                <v-row>
                    <v-col cols="auto">
                        <BasicBtn text="Zobrazit" short-text=" " icon-name="map" primary></BasicBtn>
                    </v-col>
                </v-row>
            </v-col>
        </v-row>
        <v-row v-else>
            <v-col cols="12">
                <v-row>
                    <v-col cols="12">
                        <v-row class="align-center">
                            <v-col cols="auto pb-0">
                                <h2>Název oblasti: </h2>
                            </v-col>
                            <v-col cols="6">
                                <v-text-field
                                    v-model="preparedDivision.name"
                                    variant="underlined"
                                    hide-details
                                    label="Název oblasti*"
                                    required
                                >
                                </v-text-field>
                            </v-col>
                        </v-row>
                    </v-col>
                </v-row>
                <v-row>
                    <v-col cols="12">
                        <v-row class="align-center">
                            <v-col cols="auto pb-0">
                                <h2>Popis oblasti: </h2>
                            </v-col>
                            <v-col cols="6">
                                <v-textarea
                                    v-model="preparedDivision.description"
                                    variant="underlined"
                                    hide-details
                                    label="Popis oblasti*"
                                    rows="2"
                                    required
                                >
                                </v-textarea>
                            </v-col>
                        </v-row>
                    </v-col>
                </v-row>
                <v-row>
                    <v-col cols="auto">
                        <BasicBtn text="Uložit změny" short-text="Uložit" iconName="save" @click="createDivision" primary/>
                    </v-col>
                    <v-col cols="auto">
                        <BasicBtn text="Zrušit" short-text="Zrušit" iconName="cancel" @click="cancelAddingDivision" :primary="false"/>
                    </v-col>
                </v-row>
            </v-col>
        </v-row>
    </div>
</template>
<script setup>
import {useDivisionsStore} from "@/store/DivisionsStore";
import {useUserStore} from "@/store/UserStore";
import {useActivityStore} from "@/store/ActivityStore";
import {storeToRefs} from "pinia";
import {onMounted, ref} from "vue";
import CustomConfirmDialog from "@/components/CustomConfirmDialog.vue";
import {isAdminOrManager, keycloak} from "@/main";
import BasicBtn from "@/components/BasicBtn.vue";
import {useRouter} from "vue-router";

name = 'DivisionManagementView'

const divisionStore = useDivisionsStore()
const {divisionId, divisions, division, preparedDivision} = storeToRefs(divisionStore)


const addingDivision = ref(false)


const userStore = useUserStore()
const {users, userToken} = storeToRefs(userStore)

if (isAdminOrManager()) {
    divisionStore.fetchDivisions()
} else {
    divisionStore.fetchDivisionsByUser(userToken.value.sub)
}

const activityStore = useActivityStore()
const {activities} = storeToRefs(activityStore)
const copiedDivision = ref(null)

const editingDivision = ref(null)
const deletingDivision = ref(null)
const showDeleteDialog = ref(false)

const canceledDivision = ref(false)

if (isAdminOrManager()) {
    userStore.fetchAllUsers()
    activityStore.fetchActivitiesWithoutDivision()
} else {
    activities.value = []
}

const router = useRouter()


const getActivitiesForDivision = (division) => {
    const activitiesForDivision = []
    activities.value.map(activity => {
        if (activity.division_id === division.id) {
            activitiesForDivision.push(activity)
        }
    })
    return activitiesForDivision
}


const getUsersForSelect = () => {
    const usersForSelect = []
    users.value.map(user => {
        usersForSelect.push({
            title: user.firstName + ' ' + user.lastName,
            value: user.id
        })
    })
    return usersForSelect
}


const startEditing = (division) => {
    copiedDivision.value = {...division}
    editingDivision.value = division
}

const resetDivision = () => {
    const indexToReplace = divisions.value.findIndex(division => division.id === copiedDivision.value.id)
    divisions.value[indexToReplace] = copiedDivision.value
    editingDivision.value = null
    canceledDivision.value = true
}



const findUser = (division) => {
    const listOfUsers = []
    users.value.map(user => {
        division.list_id_users.map(id => {
            if (user.id === id) {
                listOfUsers.push(user)
            }
        })
    })
    return listOfUsers
}

const clearInputs = () => {
    preparedDivision.value = {
        name: '',
        description: '',
        list_id_users: [],
    }
}

const cancelAddingDivision = () => {
    clearInputs()
    addingDivision.value = false
}

const createDivision = async () => {
    if (preparedDivision.value.name === '' || preparedDivision.value.description === '') {
        return
    }
    await divisionStore.addDivision(preparedDivision.value)
    clearInputs()
    addingDivision.value = false
}



const editDivision = async (division) => {
    if (editingDivision.value && division.name) {
        await divisionStore.editDivision(division)
        editingDivision.value = null
    } else {
        editingDivision.value = division
    }
}

const selectedDivision = (division) => {
    if (editingDivision.value || canceledDivision.value || deletingDivision.value) {
        canceledDivision.value = false
        return
    } else {
        divisionId.value = division.id
        divisionStore.division = {...division}
        router.push({name: 'HomeView'})
    }

}

const attemptToDeleteDivision = (division) => {
    deletingDivision.value = division
    showDeleteDialog.value = true
}


const deleteDivision = () => {
    divisionStore.deleteDivision(deletingDivision.value)
    deletingDivision.value = null
    showDeleteDialog.value = false
}


</script>
<style scoped>
.start-div {
    padding: 10vh 2vw;
    min-height: 100vh;
    background-color: #d2d2d2
}

.division-class {
    background-color: #eaeaea;
    padding: 2vh 2vw;
    margin: 2vh 0;
    border-radius: 20px;
}

.division-class:hover {
    background-color: #efefef;
    cursor: pointer;
}

.v-card {
    overflow: scroll;
}

.smaller-cards {
    border-radius: 8px;
    max-height: 20vh;
    overflow: scroll;
    max-width: 250px;
}

</style>