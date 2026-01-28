import { defineStore } from 'pinia'
import {ref, computed, reactive} from 'vue'
import get from 'axios'
import Config from "@/config";
import axios from "axios";

type State = {
    shippings: [],
    shipping: any,
    shippingId: number,
}

export const useShippingsStore = defineStore('shippings', {

    state: (): State => reactive({
        shippings: [],
        shipping: null,
        shippingId: 0,
        preparedShipping: {
            title: "",
            text: "",
            latitude_start: 0.0,
            longitude_start: 0.0,
            latitude_end: 0.0,
            longitude_end: 0.0,
            state: "",
            activity_id: "",
            time: new Date(),
        }
    }),

    getters: {
        getShippingStateList(): { title: string; value: string; }[] {
            return [{title: 'Připravený', value: 'Připravený'},
                {title: 'V procesu', value: 'V procesu'},
                {title: 'Dokončeny', value: 'Dokončeny'},]
        },

        getShipping(): any {
            return this.shipping
        }
    },

    actions: {
        async fetchShippings(): Promise<void> {
            try {
                const response = await get(Config.VITE_BACKEND_ADDRESS + 'shippings', {headers: {token: keycloak?.token}})
                this.shippings = response.data
            } catch (error) {
                console.error('Error fetching shippings', error);
            }
        },

        async fetchShippingById(id: string): Promise<void> {
            try {
                const response = await get(Config.VITE_BACKEND_ADDRESS + 'shippings/' + id, {headers: {token: keycloak?.token}})
                this.shipping = response.data
                return response.data

            } catch (error) {
                console.error('Error fetching shippings', error);
            }
        },

        async fetchShippingsByUser(userId: number): Promise<void> {
            try {
                const response = await get(Config.VITE_BACKEND_ADDRESS + 'shippings/user/' + userId, {headers: {token: keycloak?.token}})
                this.shippings = response.data
            } catch (error) {
                console.error('Error fetching shippings', error);
            }
        },

        async editShipping(shipping: any): Promise<void> {
            try {
                const response = await axios.put(Config.VITE_BACKEND_ADDRESS + 'shippings/' + shipping.id, shipping, {headers: {token: keycloak?.token}})
                if (response.data._id) {
                    response.data.id = response.data._id
                    delete response.data._id
                }
                this.shipping = response.data
            } catch (error) {
                console.error('Error fetching shippings', error);
            }

            return this.shipping
        },

        async addShipping(shipping: any): Promise<void> {
            try {
                const response = await axios.post(Config.VITE_BACKEND_ADDRESS + 'shippings', shipping, {headers: {token: keycloak?.token}})
                if (response.data._id) {
                    response.data.id = response.data._id
                    delete response.data._id
                }
                this.shipping = response.data
                this.shippings.push(this.shipping)
            } catch (error) {
                console.error('Error fetching shippings', error);
            }

            return this.shipping
        },

        async deleteShipping(shipping: any): Promise<void> {
            try {
                const response = await axios.delete(Config.VITE_BACKEND_ADDRESS + 'shippings/' + shipping.id, {headers: {token: keycloak?.token}})
                this.shipping = response.data

                // replace shipping in shippings
                const index = this.shippings.findIndex((d: any) => d.id === shipping.id)
                this.shippings.splice(index, 1)


            } catch (error) {
                console.error('Error fetching shippings', error);
            }

            return this.shipping
        }

    }
})

export const hasShipping = computed(() => {
    return this.shippingId !== 0
})
