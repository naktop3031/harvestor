<template>
    <div id="app-bar">
        <v-row class="pa-4" justify="space-between" no-gutters>
            <v-col cols="auto">
                <v-btn rounded="pill" @click="() => division = null" :to="{'path': '/'}"><span class="material-icons mr-md-2">forest</span><span v-if="windowWidth >= Config.breakpoints.md">{{division ? division.name : 'Harvestor'}}</span></v-btn>
            </v-col>
            <v-col v-if="windowWidth >= Config.breakpoints.lg" cols="auto" id="top-bar-stack">
                <v-btn class="cap-btn" variant="plain" @click="divisionClick"><span class="material-icons mr-2">fact_check</span>Oblasti</v-btn>
                <v-btn :disabled="!divisionId" :class=" divisionId ? 'cap-btn' : 'cap-btn blocked-btn'" variant="plain" :to="{'name': 'HomeView'}"><span class="material-icons mr-2">place</span>Mapa</v-btn>
                <v-btn v-if="isAdminOrManager()" class="cap-btn" variant="plain" :to="{'name': 'UserManagementView'}"><span class="material-icons mr-2">people_alt</span>Správa užívatelů</v-btn>
            </v-col>
            <v-col v-if="windowWidth >= Config.breakpoints.lg" cols="auto">
                <v-btn class="cap-btn" rounded="pill" @click="() => showUserOptions = true"><span class="material-icons mr-2">account_circle</span>{{ keycloak.idTokenParsed ? keycloak.idTokenParsed?.given_name + ' ' + keycloak.idTokenParsed?.family_name : 'Užívatel' }}</v-btn>
            </v-col>
            <v-menu v-if="windowWidth <= Config.breakpoints.lg">
                <template v-slot:activator="{ props }">
                    <v-btn
                        rounded="pill"
                        :ripple="false"
                        class="px-0"
                        v-bind="props"
                        @click="toggleMenu"
                        v-click-outside="() => mobileMenuShown = false"
                        @keydown.escape="toggleMenu"
                    >
                        <div class="menu-icon" :class="mobileMenuShown ? 'active' : ''">
                            <span></span>
                            <span></span>
                            <span></span>
                        </div>
                    </v-btn>
                </template>
                <v-list class="mobile-menu-pop">
                    <v-list-item @click="mobileMenu()">
                        <v-btn class="cap-btn" variant="plain" @click="divisionClick"><span class="material-icons mr-2">fact_check</span>Oblasti</v-btn>
                    </v-list-item>
                    <v-list-item @click="mobileMenu()">
                        <v-btn class="cap-btn" variant="plain" :to="{'name': 'HomeView'}"><span class="material-icons">place</span>Mapa</v-btn>
                    </v-list-item>
                    <v-list-item v-if="isAdminOrManager()" @click="mobileMenu()">
                        <v-btn class="cap-btn" variant="plain" :to="{'name': 'UserManagementView'}"><span class="material-icons mr-2">people_alt</span>Správa užívatelů</v-btn>
                    </v-list-item>
                    <v-list-item @click="mobileMenu()">
                        <BasicBtn text="Zobrazit profil" iconName="face" @click="toProfile" primary/>
                    </v-list-item>
                    <v-list-item @click="mobileMenu()">
                        <BasicBtn variant="plain" iconName="analytics" @click="toStats" text="Statistiky" primary></BasicBtn>
                    </v-list-item>
                    <v-list-item @click="mobileMenu()">
                        <BasicBtn text="Odhlásit se" iconName="logout" @click="logout" primary/>
                    </v-list-item>
                </v-list>
            </v-menu>
        </v-row>
        <v-row justify="end">
            <v-col @click:outside="() => showUserOptions = false" class="user-menu" cols="auto" v-if="showUserOptions">
                <v-row no-gutters justify="end">
                    <v-col cols="auto" class="pa-0">
                        <span style="cursor: pointer; font-size: 2em;" @click="() => showUserOptions = false" class="material-icons pa-0">cancel</span>
                    </v-col>
                </v-row>
                <v-row v-if="keycloak.idTokenParsed" justify="end">
                    <v-col cols="auto" class="pt-0">
                        <BasicBtn text="Zobrazit profil" iconName="face" @click="toProfile" primary/>
                    </v-col>
                </v-row>
                <v-row v-if="keycloak.idTokenParsed" justify="end">
                    <v-col class="py-0" cols="auto">
                        <BasicBtn variant="plain" iconName="analytics" @click="toStats" text="Statistiky" primary></BasicBtn>
                    </v-col>
                </v-row>
                <v-row v-if="keycloak.idTokenParsed" justify="end">
                    <v-col cols="auto">
                        <BasicBtn text="Odhlásit se" iconName="logout" @click="logout" primary/>
                    </v-col>
                </v-row>
            </v-col>
        </v-row>
    </div>
</template>
<script>
import {ref, onMounted, computed} from 'vue'
import Config from '@/config'
import BasicBtn from "@/components/BasicBtn.vue";
import {useUserStore} from "@/store/UserStore";
import {setMapStoreSuffix, storeToRefs} from "pinia";
import {isAdminOrManager, keycloak} from "@/main";
import {useRouter} from "vue-router";
import {useDivisionsStore} from "@/store/DivisionsStore";
import {useMapStore} from "@/store/MapStore";
import {useActivityStore} from "@/store/ActivityStore";
import {Vector} from "ol/layer";
import DivisionManagementView from "@/views/DivisionManagementView.vue";

export default {
    name: 'TopBar',
    components: {BasicBtn},

    setup: function () {
        const router = useRouter()
        const mobileMenuShown = ref(false)
        const windowWidth = ref(window.innerWidth)
        const showUserOptions = ref(false)

        const userStore = useUserStore()
        const {getUser} = storeToRefs(userStore)

        const divisionStore = useDivisionsStore()
        const {divisionId, division} = storeToRefs(divisionStore)

        const mapStore = useMapStore()
        const {map} = storeToRefs(mapStore)

        const activityStore = useActivityStore()
        const {activities} = storeToRefs(activityStore)

        onMounted(async () => {
            window.addEventListener('resize', () => {
                windowWidth.value = window.innerWidth
            })

        })
        const toggleMenu = () => {
            mobileMenuShown.value = !mobileMenuShown.value
        }

        const logout = () => {
            keycloak.logout()
        }


        const addUser = () => {
            userStore.addUser()
        }

        const toStats = () => {
            router.push({name: 'UserStatistics'})
            showUserOptions.value = false
        }


        const toProfile = () => {
            router.push({name: 'UserProfileView'})
            showUserOptions.value = false
        }

        const divisionClick = () => {
            router.push({name: 'DivisionManagementView'})
            divisionStore.divisionId = null
            divisionStore.division = null
        }


        const mobileMenu = () => {
            mobileMenuShown.value = !mobileMenuShown.value
        }

        return {
            mobileMenuShown,
            toggleMenu,
            windowWidth,
            showUserOptions,
            userStore,
            mobileMenu,
            Config,
            logout,
            addUser,
            keycloak,
            isAdminOrManager,
            toProfile,
            divisionId,
            division,
            divisionClick,
            toStats
        }
    }
}
</script>
<style scoped>
.v-btn--variant-plain {
    opacity: 0.9 !important;
}

.cap-btn {
    text-transform: capitalize !important;
}

.blocked-btn {
    opacity: 0.5 !important;
    cursor: not-allowed !important;
}


#top-bar-stack {
    background-color: rgba(246,246,246,0.9);
    border-radius: 50px;
    box-shadow: 0px 3px 1px -2px rgba(0, 0, 0, 0.2);
}

.mobile-menu-pop {
    position: relative;
    top: 25px;
    left: 15px;
    height: 100px;
    color: #1a1a1a;
}

.menu-icon {
    width: 1.3em;
    height: 1.02em;
    position: relative;
    cursor: pointer;
}

.menu-icon span {
    display: block;
    width: 1.5em;
    height: 3px;
    border-radius: 15px;
    background-color: #1a1a1a;
    transition: all 0.3s ease;
    position: absolute;
    left: 0;
}

.menu-icon span:nth-child(1) {
    top: 0;
}

.menu-icon span:nth-child(2) {
    top: 50%;
    transform: translateY(-50%);
}

.menu-icon span:nth-child(3) {
    bottom: 0;
}

.menu-icon.active span:nth-child(1) {
    top: 50%;
    transform: translateY(-50%) rotate(45deg);
}

.menu-icon.active span:nth-child(2) {
    opacity: 0;
}

.menu-icon.active span:nth-child(3) {
    bottom: 50%;
    transform: translateY(50%) rotate(-45deg);
}

.v-menu {
    border-radius: 8px;
}

.user-menu {
    background-color: rgb(246,246,246);
    border-radius: 20px !important;
    margin-right: 28px;
    max-width: 300px;
}
</style>