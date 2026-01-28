import { createApp } from 'vue'
import App from './App.vue'
import router from './router'
import vuetify from './plugins/vuetify'
import { loadFonts } from './plugins/webfontloader'
import { createPinia } from 'pinia'
import Keycloak from "keycloak-js"
import type {KeycloakConfig} from "keycloak-js";
import Config from "@/config";
import axios from "axios";

loadFonts()

export const keycloakConfig: KeycloakConfig = {
    realm: Config.keycloakConfig.realm,
    clientId: Config.keycloakConfig.clientId,
    url: Config.keycloakConfig.url,
}


export const keycloak = new Keycloak(keycloakConfig)

await keycloak.init({
    onLoad: 'login-required',
}).then(async (authenticated) => {
    if (authenticated) {
        const RegisterResponse = await axios.post(Config.VITE_BACKEND_ADDRESS + 'user/', {
            mail: keycloak.idTokenParsed?.email,
            first_name: keycloak.idTokenParsed?.given_name,
            last_name: keycloak.idTokenParsed?.family_name
        })
        const statsData = {keycloak_id: keycloak.idTokenParsed?.sub, harvested_trees: 0, number_of_worked_hours: 0}
        const statsResponse = await axios.post(Config.VITE_BACKEND_ADDRESS + 'stats/', statsData, {headers: {token: keycloak?.token}})
    }
}).catch((error) => {
    console.error('Keycloak initialization failed', error)
})

export const isAdminOrManager = (): boolean => {
    return keycloak.hasRealmRole('admin_harvestor') || keycloak.hasRealmRole('manager_harvestor')
}

const pinia = createPinia()

createApp(App)
    .use(router)
    .use(vuetify)
    .use(pinia)
    .mount('#app')
