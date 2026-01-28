import { defineStore } from 'pinia'
import {ref, computed, reactive} from 'vue'
import get from 'axios'
import post from 'axios'
import Config from "@/config";
import {keycloak, keycloakConfig} from "@/main";
import axios from "axios";

type State = {
    users: any,
    user: any
}

export const useUserStore = defineStore('user', {

    state: (): State => reactive({
        users: [],
        user: {},
    }),

    getters: {
        getUsersForSelect(): Array<any> {
            return this.users.map((user: any) => {
                return {
                    title: `${user.firstName} ${user.lastName}`,
                    value: user.id
                }
            })
        },

        getUsers(): Array<any> {
            return this.users
        },

        userToken(): Object | undefined {
            return keycloak.tokenParsed
        },

        getUser(): any {
            return this.user
        },

        getUserById: (state) => (id: string) => {
            return state.users.find((user: any) => user.id === id)
        }
    },

    actions: {
        async fetchAllUsers(): Promise<void> {

            // Use Keycloak Admin REST API to get users
            try {
                const response = await axios.get(
                    `${keycloakConfig.url}/admin/realms/${keycloakConfig.realm}/users`,
                    {
                        headers: {
                            Authorization: `Bearer ${keycloak.token}`,
                        },
                    }
                );

                this.users = response.data;
            } catch (error) {
                console.error('Error fetching users from Keycloak', error);
                // refresh page
                window.location.reload();
            }
        },

    }
})
