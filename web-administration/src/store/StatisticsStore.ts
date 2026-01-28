import { defineStore } from 'pinia'
import {ref, computed, reactive} from 'vue'
import get from 'axios'
import post from 'axios'
import Config from "@/config";
import {keycloak, keycloakConfig} from "@/main";
import axios from "axios";

type State = {
    statistics: [],
    userStats: any
}

export const useStatisticsStore = defineStore('statistics', {

    state: (): State => reactive({
        statistics: [],
        userStats: {},
    }),

    getters: {
        getUserStats(): any {
            return this.userStats
        }
    },

    actions: {
        async fetchStatisticsByUser(): Promise<void> {
            try {
                const response = await get(Config.VITE_BACKEND_ADDRESS + 'stats/'+ keycloak.idTokenParsed?.sub, {headers: {token: keycloak?.token}})
                this.userStats = response.data
            } catch (error) {
                console.error('Error fetching statistics', error);
            }
        },

        async fetchStatistics(): Promise<void> {
            try {
                const response = await get(Config.VITE_BACKEND_ADDRESS + 'stats', {headers: {token: keycloak?.token}})
                this.statistics = response.data
            } catch (error) {
                console.error('Error fetching statistics', error);
            }
        }

    }
})
