import { defineStore } from 'pinia'
import {ref, computed, reactive} from 'vue'
import axios from "axios";
import Config from "@/config";
import {useUserStore} from "@/store/UserStore";
import {keycloak} from "@/main";

function removeJunkFromDateTime(activity: any) {
    if (activity) {
        activity.datetime = activity.time
        activity.datetime = activity.time.replace('T', ' ')
        activity.datetime = activity.datetime.replace('Z', '')
        activity.datetime = activity.datetime.includes('.') ? activity.datetime.split('.')[0] : activity.datetime
        activity.time = activity.time.includes(' ') ? activity.time.split(' ')[0] : activity.time
        activity.time = activity.time.includes('T') ? activity.time.split('T')[0] : activity.time
    }

    return activity
}

type State = {
    preparedActivity: {
        name: string;
        text: string;
        latitude: null;
        longitude: null;
        subpage_link: string;
        state: string;
        user_id: string;
        time: string;
        wood: {
            amount: null;
            type: string;
            quality: null;
            averageLength: null;
        },
        division_id: string
    },
    activity: any,
    activities: [],
    selectedItems: [],
    selectedActivityId: string,
    editingActivity: Boolean,
    isDrawing: Boolean,
    divisionActivities: any,
    filteredActivities: any

}

export const useActivityStore = defineStore('activity', {

    state: (): State => ({
        activities: [],
        selectedItems: [],
        preparedActivity: {
            name: "",
            text: "",
            latitude: null,
            longitude: null,
            subpage_link: "",
            state: "",
            user_id: "",
            time: "",
            wood: {
                amount: null,
                type: "",
                quality: null,
                averageLength: null,
            }
        },
        activity: {},
        selectedActivityId: null,
        editingActivity: false,
        isDrawing: false,
        divisionActivities: [],
        filteredActivities: []
    }),

    getters: {

        getPreparedActivity(): any {
            return this.preparedActivity
        },

        getActivityStateList(): { title: string; value: string; }[] {
            return [{title: 'Připravená', value: 'Připravená'},
                {title: 'V procesu', value: 'V procesu'},
                {title: 'Dokončena', value: 'Dokončena'},]
        },

        getWoodQualityList(): { title: string; value: string; }[] {
            return [{title: 'Dobrá', value: 'Dobrá'},
                {title: 'Střední', value: 'Střední'},
                {title: 'Špatná', value: 'Špatná'},]
        },

        getWoodTypesList(): { title: string; value: string; }[] {
            return [{title: 'Dobrá', value: 'Dobrá'},
                {title: 'Střední', value: 'Střední'},
                {title: 'Špatná', value: 'Špatná'},]
        },

        getActivities(): any {
            if (this.activities) {
                this.activities.map((activity: any) => {
                    activity = removeJunkFromDateTime(activity)
                })
            }
            return this.activities
        },

        getActivityById: (state) => (id: string) => {
            return state.activities.find(activity => activity.id === id)
        },
    },

    actions: {
        async fetchAllActivities( divisionId: string): Promise<void> {
            const response = await axios.get(Config.VITE_BACKEND_ADDRESS + 'activities' + "/" + divisionId)
            response.data.map((activity: any) => {
                activity = removeJunkFromDateTime(activity)
            })
            this.activities = response.data

            return response.data
        },

        async fetchActivitiesWithoutDivision(): Promise<void> {

            const response = await axios.get(Config.VITE_BACKEND_ADDRESS + 'activities', {headers: {token: keycloak?.token}})
            response.data.map((activity: any) => {
                activity = removeJunkFromDateTime(activity)
            })
            this.activities = response.data
            return response.data
        },

        async fetchActivityById(id: string, divisionId: string): Promise<void> {
            const response = await axios.get(Config.VITE_BACKEND_ADDRESS + 'activity/' + id + "/" + divisionId, {headers: {token: keycloak?.token}})
            response.data = removeJunkFromDateTime(response.data)
            this.activity = response.data
            return response.data
        },

        async fetchActivityByIdWithoutDivision(id: string): Promise<void> {
            const response = await axios.get(Config.VITE_BACKEND_ADDRESS + 'activity/' + id, {headers: {token: keycloak?.token}})
            response.data = removeJunkFromDateTime(response.data)
            this.activity = response.data
            return response.data
        },

        async fetchPhotoById(id: string, filename: string): Promise<void> {
            const response = await axios.get(Config.VITE_BACKEND_ADDRESS + 'activity_photos/' + id + "/" + filename)
            return response.data
        },

        async fetchAllUserActivities(userId: string, divisionId: string): Promise<void> {
            const response = await axios.get(Config.VITE_BACKEND_ADDRESS + 'activities' + "/" + divisionId)
            response.data.map((activity: any) => {
                activity = removeJunkFromDateTime(activity)
            })

            this.activities = response.data.filter((activity: any) => activity.user_id === userId)
        },

        async addActivity(activity: any, divisionId: string): Promise<void> {
            const response = await axios.post(Config.VITE_BACKEND_ADDRESS + 'activity', activity, {headers: {token: keycloak?.token}})
            if (response.data._id) {
                response.data.id = response.data._id
                delete response.data._id
            }
            response.data = removeJunkFromDateTime(response.data)
            if (response.data.division_id === divisionId) {
                this.activities.unshift(response.data)
            }
            return response.data
        },

        async deletePhoto(photoName: string, activityId: string): Promise<void> {
            const response = await axios.delete(Config.VITE_BACKEND_ADDRESS + 'activity_photos/' + activityId + "/" + photoName)
            return response.data

        },

        async deleteActivity(id: string): Promise<void> {
            const response = await axios.delete(Config.VITE_BACKEND_ADDRESS + 'activity/' + id, {headers: {token: keycloak?.token}})
            // Find the index of the activity to be removed
            const indexToRemove = this.activities.findIndex(activity => (activity.id ? activity.id : activity._id) === id);
            if (indexToRemove !== -1) {
                this.activities.splice(indexToRemove, 1)
                this.selectedItems = []
            }
            return response.data
        },

        async finishEditActivity(editedActivity: any): Promise<void> {
            editedActivity.time = new Date().toISOString()
            const user = editedActivity.user
            delete editedActivity.user

            const response = await axios.put(Config.VITE_BACKEND_ADDRESS + 'activity/' + editedActivity.id, editedActivity, {headers: {token: keycloak?.token}});
            if (response.data._id) {
                response.data.id = response.data._id
                delete response.data._id
            }
            const indexToReplace = this.activities.findIndex((activity: any) => (activity.id ? activity.id : activity._id) === editedActivity.id);
            if (indexToReplace !== -1) {
                editedActivity.user = user
                editedActivity = removeJunkFromDateTime(editedActivity)
                this.activities[indexToReplace] = editedActivity;
                this.activities.sort((a: any, b: any) => {
                    return new Date(b.time).getTime() - new Date(a.time).getTime()
                })
            }

            return response.data;
        }

    }
})
