import { defineStore } from 'pinia'
import {ref, computed, reactive} from 'vue'
import get from 'axios'
import Config from "@/config";
import axios from "axios";
import {keycloak} from "@/main";

type State = {
    divisions: [],
    division: any,
    divisionId: number,
    preparedDivision: {
        name: string;
        description: string;
        list_of_users: Array<any>;
    }
}

export const useDivisionsStore = defineStore('divisions', {

    state: (): State => reactive({
        divisions: [],
        division: null,
        divisionId: 0,
        preparedDivision: {
            name: "",
            description: "",
            list_of_users: [],
        }
    }),

    getters: {
    },

    actions: {
        async fetchDivisions(): Promise<void> {
            try {
                const response = await get(Config.VITE_BACKEND_ADDRESS + 'divisions', {headers: {token: keycloak?.token}})
                this.divisions = response.data
            } catch (error) {
                console.error('Error fetching divisions', error);
            }
        },

        async fetchDivisionById(id: number): Promise<void> {
            try {
                const response = await get(Config.VITE_BACKEND_ADDRESS + 'divisions/' + id)
                this.division = response.data
            } catch (error) {
                console.error('Error fetching divisions', error);
            }
        },

        async fetchDivisionsByUser(userId: number): Promise<void> {
            try {
                const response = await get(Config.VITE_BACKEND_ADDRESS + 'divisions/user/' + userId, {headers: {token: keycloak?.token}})
                this.divisions = response.data
            } catch (error) {
                console.error('Error fetching divisions', error);
            }
        },

        async editDivision(division: any): Promise<void> {
            try {
                const response = await axios.put(Config.VITE_BACKEND_ADDRESS + 'divisions/' + division.id, division, {headers: {token: keycloak?.token}})
                if (response.data._id) {
                    response.data.id = response.data._id
                    delete response.data._id
                }
                this.division = response.data
            } catch (error) {
                console.error('Error fetching divisions', error);
            }

            return this.division
        },

        async addDivision(division: any): Promise<void> {
            try {
                const response = await axios.post(Config.VITE_BACKEND_ADDRESS + 'divisions', division, {headers: {token: keycloak?.token}})
                if (response.data._id) {
                    response.data.id = response.data._id
                    delete response.data._id
                }
                this.division = response.data
                this.divisions.push(this.division)
            } catch (error) {
                console.error('Error fetching divisions', error);
            }

            return this.division
        },

        async deleteDivision(division: any): Promise<void> {
            try {
                const response = await axios.delete(Config.VITE_BACKEND_ADDRESS + 'divisions/' + division.id, {headers: {token: keycloak?.token}})
                this.division = response.data

                // replace division in divisions
                const index = this.divisions.findIndex((d: any) => d.id === division.id)
                this.divisions.splice(index, 1)


            } catch (error) {
                console.error('Error fetching divisions', error);
            }

            return this.division
        }

    }
})

export const hasDivision = computed(() => {
    return this.divisionId !== 0
})
