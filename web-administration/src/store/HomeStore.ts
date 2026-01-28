import { defineStore } from 'pinia'
import {ref, computed, reactive} from 'vue'
import get from 'axios'
import Config from "@/config";

type State = {
    activities: [],
    users: [],
}

export const useHomeStore = defineStore('home', {

    state: (): State => reactive({
        activities: [],
        users: [],
    }),

    actions: {
    }
})
