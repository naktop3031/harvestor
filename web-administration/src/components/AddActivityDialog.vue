<template>
    <div>
        <v-row justify="space-between" class="align-center sticky-section">
            <v-col cols="auto">
                <h2>Nová aktivita</h2>
            </v-col>
            <v-col cols="auto">
                <BasicBtn text="Zpět" iconName="arrow_circle_left" @click="$emit('close')" />
            </v-col>
        </v-row>
        <v-form class="px-8 pb-4" ref="form">
            <v-row>
                <v-col
                    cols="12"
                >
                    <v-text-field
                        v-model="preparedActivity.name"
                        variant="underlined"
                        label="Nadpis*"
                        required
                        :rules="required"
                    ></v-text-field>
                </v-col>
                <v-col
                    cols="12"
                >
                    <v-textarea
                        v-model="preparedActivity.text"
                        label="Text*"
                        variant="underlined"
                        rows="2"
                        :rules="required"
                    ></v-textarea>
                </v-col>
                <v-col cols="12">
                    <v-select
                        v-model="preparedActivity.state"
                        variant="underlined"
                        label="Stav aktivity*"
                        :items="getActivityStateList"
                        required
                        :rules="required"
                    ></v-select>
                </v-col>
            </v-row>
            <v-row>
                <v-col cols="12">
                    <h2>Výběr lokace</h2>
                </v-col>
            </v-row>
            <v-row justify="space-between" class="align-center" no-gutters>
                <v-col
                    cols="12"
                    md="5"
                >
                    <v-text-field
                        v-model="longitude"
                        variant="underlined"
                        label="Longtitude*"
                        required
                        type="number"
                        :rules="required"
                    ></v-text-field>
                </v-col>
                <v-col
                    cols="12"
                    md="5"
                >
                    <v-text-field
                        v-model="latitude"
                        variant="underlined"
                        label="Latitude*"
                        required
                        type="number"
                        :rules="required"
                    ></v-text-field>
                </v-col>
                <v-col cols="auto" class="mt-4 mt-md-0">
                    <BasicBtn @click="switchDrawing" text="vybrat" icon-name="gps_fixed"></BasicBtn>
                </v-col>
            </v-row>
            <v-row>
                <v-col cols="12">
                    <h2>Informace o zaměstnanci</h2>
                </v-col>
            </v-row>
            <v-row class="mb-8" no-gutters justify="space-between">
                <v-col cols="12" sm="8" md="6">
                    <v-select
                        v-model="preparedActivity.user_id"
                        variant="underlined"
                        label="Zodpovědný pracovník*"
                        :items="getUsersForSelect"
                        required
                        :rules="required"
                    ></v-select>
                </v-col>
                <v-col
                    cols="12"
                >
                    <v-card class="link-section">
                        <v-row>
                            <v-col cols="auto">
                                <h3>Link pro speditéra aktivity</h3>
                            </v-col>
                            <v-col v-if="!showTemporaryLink" cols="auto" class="pt-0">
                                <BasicBtn text="Vygenerovat link" short-text="Vygenerovat" icon-name="link" @click="createsShippingOrder"></BasicBtn>
                            </v-col>
                        </v-row>
                        <div v-if="showTemporaryLink">
                            <v-row>
                                <v-col cols="12" class="pb-0">
                                    <h3>Nadpis pre speditéra</h3>
                                </v-col>
                                <v-col cols="12" class="py-0">
                                    <v-text-field
                                        v-model="temporaryLink.title"
                                        variant="underlined"
                                        label="Nadpis*"
                                        required
                                        :rules="required"
                                    ></v-text-field>
                                </v-col>
                            </v-row>
                            <v-row>
                                <v-col cols="12" class="pb-0">
                                    <h3>Poznámky pre speditéra</h3>
                                </v-col>
                                <v-col cols="12" class="py-0">
                                    <v-textarea
                                        v-model="temporaryLink.text"
                                        variant="underlined"
                                        label="Poznámky*"
                                        rows="2"
                                        required
                                        :rules="required"
                                    ></v-textarea>
                                </v-col>
                            </v-row>
                            <v-row class="align-center">
                                <v-col cols="auto" class="pr-1">
                                    <h3>Výběr lokace</h3>
                                </v-col>
                                <v-col cols="auto" class="pl-0">
                                    <h2>vyzvednutí</h2>
                                </v-col>
                            </v-row>
                            <v-row justify="space-between" class="align-center" no-gutters>
                                <v-col
                                    cols="12"
                                    md="5"
                                >
                                    <v-text-field
                                        v-model="longitudeLinkStart"
                                        variant="underlined"
                                        label="Longtitude*"
                                        required
                                        type="number"
                                        :rules="required"
                                    ></v-text-field>
                                </v-col>
                                <v-col
                                    cols="12"
                                    md="5"
                                >
                                    <v-text-field
                                        v-model="latitudeLinkStart"
                                        variant="underlined"
                                        label="Latitude*"
                                        required
                                        type="number"
                                        :rules="required"
                                    ></v-text-field>
                                </v-col>
                                <v-col cols="auto" class="mt-4 mt-md-0">
                                    <BasicBtn @click="switchDrawingLinkStart" text="vybrat" icon-name="gps_fixed"></BasicBtn>
                                </v-col>
                            </v-row>
                            <v-row class="align-center">
                                <v-col cols="auto" class="pr-1">
                                    <h3>Výběr lokace</h3>
                                </v-col>
                                <v-col cols="auto" class="pl-0">
                                    <h2>dovozu</h2>
                                </v-col>
                            </v-row>
                            <v-row justify="space-between" class="align-center" no-gutters>
                                <v-col
                                    cols="12"
                                    md="5"
                                >
                                    <v-text-field
                                        v-model="longitudeLinkEnd"
                                        variant="underlined"
                                        label="Longtitude*"
                                        required
                                        type="number"
                                        :rules="required"
                                    ></v-text-field>
                                </v-col>
                                <v-col
                                    cols="12"
                                    md="5"
                                >
                                    <v-text-field
                                        v-model="latitudeLinkEnd"
                                        variant="underlined"
                                        label="Latitude*"
                                        required
                                        type="number"
                                        :rules="required"
                                    ></v-text-field>
                                </v-col>
                                <v-col cols="auto" class="mt-4 mt-md-0">
                                    <BasicBtn @click="switchDrawingLinkEnd" text="vybrat" icon-name="gps_fixed"></BasicBtn>
                                </v-col>
                            </v-row>
                            <v-row>
                                <v-col cols="12">
                                    <v-select
                                        v-model="preparedShipping.state"
                                        variant="underlined"
                                        label="Stav dovozu*"
                                        :items="getShippingStateList"
                                        required
                                        :rules="required"
                                    ></v-select>
                                </v-col>
                            </v-row>
                            <v-row>
                                <v-col cols="auto">
                                    <BasicBtn @click="cancelTemporaryLink" text="Zrušit link" icon-name="cancel"></BasicBtn>
                                </v-col>
                            </v-row>
                        </div>
                    </v-card>
                </v-col>
            </v-row>
            <v-row class="align-center">
                <v-col cols="auto">
                    <h3>Oblast aktivity</h3>
                </v-col>
                <v-col class="pt-0" cols="12" md="8" >

                    <v-select
                        label="Spadajúca oblast*"
                        v-model="preparedActivity.division_id"
                        :items="divisionsList"
                        variant="underlined"
                        required
                        :rules="required"
                    >
                    </v-select>
                </v-col>
            </v-row>
            <v-row>
                <v-switch v-model="showTreesInfo" @click="clearWoodFields" label="Chci přidat informace o stromech" inset></v-switch>
            </v-row>
            <div v-if="showTreesInfo" class="another-section mx-n10 py-6">
                <v-row class="px-10">
                    <v-col>
                        <h2>Informace o stromech</h2>
                    </v-col>
                </v-row>
                <v-row class="px-10">
                    <v-col cols="12" sm="6" md="4">
                        <v-text-field
                            v-model="preparedActivity.wood.amount"
                            variant="underlined"
                            label="Počet stromů*"
                            type="number"
                            :rules="requiredWood"
                        ></v-text-field>
                    </v-col>
                    <v-col cols="12" sm="6">
                        <v-text-field
                            v-model="preparedActivity.wood.type"
                            variant="underlined"
                            label="Typ stromu*"
                            :rules="requiredWood"
                        ></v-text-field>
                    </v-col>
                </v-row>
                <v-row class="px-10">
                    <v-col cols="12" sm="6">
                        <v-text-field
                            v-model="preparedActivity.wood.averageLength"
                            variant="underlined"
                            type="number"
                            label="Průměrná délka stromu (metre)*"
                            :rules="requiredWood"
                        >
                        </v-text-field>
                    </v-col>
                    <v-col cols="12" sm="6">
                        <v-select
                            v-model="preparedActivity.wood.quality"
                            variant="underlined"
                            type="number"
                            label="Kvalita stromu*"
                            :rules="requiredWood"
                            :items="getWoodQualityList"
                        >
                        </v-select>
                    </v-col>
                </v-row>
            </div>
            <v-row class="mt-4">
                <small>*označuje povinné pole</small>
            </v-row>
            <CustomAlert :showAlert="showAlert || showMapAlert" :warningText="warningText" :warningType="warningType" />
            <v-row justify="end" class="mt-2">
                <v-col cols="auto">
                    <v-btn
                        color="red darken-1"
                        variant="text"
                        style="border-radius: 20px;"
                        @click="closeDialog"
                    >
                        Zavřít
                    </v-btn>
                </v-col>
                <v-col cols="auto">
                    <BasicBtn
                        @click="addNewActivity"
                        text="Přidat"
                        icon-name="add_circle_outline"
                        :primary="true"
                    />
                </v-col>
            </v-row>
        </v-form>
    </div>
</template>
<script>
import {computed, defineComponent, ref} from 'vue'
import {useUserStore} from "@/store/UserStore";
import {useActivityStore} from "@/store/ActivityStore";
import {useMapStore} from "@/store/MapStore";
import {storeToRefs} from "pinia";
import BasicBtn from "@/components/BasicBtn.vue";
import CustomAlert from "@/components/CustomAlert.vue";
import VectorSource from "ol/source/Vector";
import VectorLayer from "ol/layer/Vector";
import {useDivisionsStore} from "@/store/DivisionsStore";
import {useShippingsStore} from "@/store/ShippingStore";

export default defineComponent({
    name: 'AddRecordDialog',
    props: {
        showRecordDialog: Boolean,
        listOfActivities: {
            type: Array,
            default: () => []
        }
    },

    components: {
        BasicBtn,
        CustomAlert
    },


    setup(props, { emit, refs }) {
        const userStore = useUserStore()
        const { users, getUsers, getUsersForSelect } = storeToRefs(userStore)

        const divisionStore = useDivisionsStore()
        const { divisions, division } = storeToRefs(divisionStore)

        const shippingStore = useShippingsStore()
        const { shippings, preparedShipping, getShippingStateList } = storeToRefs(shippingStore)
        const temporaryLink = ref(null)
        const showTemporaryLink = ref(false)

        divisionStore.fetchDivisions()


        const divisionsList = computed(() => {
            return divisions.value.map(division => {
                return {
                    title: division.name,
                    value: division.id
                }
            })
        })

        const activityStore = useActivityStore()
        const { getActivityStateList, getWoodQualityList, getPreparedActivity, activities } = storeToRefs(activityStore)

        const mapStore = useMapStore()
        const { map, isDrawing, latitude, longitude, longitudeLinkStart, latitudeLinkStart, longitudeLinkEnd, latitudeLinkEnd, showMapAlert } = storeToRefs(mapStore)

        const preparedActivity = ref(getPreparedActivity)

        preparedActivity.value.division_id = division.value.id


        // defined variables
        const localShowRecordDialog = ref(props.showRecordDialog)
        const numberMask = ref(/^-?\d*(\.\d+)?$/) // mask for number input
        const showTreesInfo = ref(false)
        const showAlert = ref(false)
        const form = ref(null)
        const required = ref([value => !!value || 'Povinné pole'])
        const requiredWood = ref([value => (!!value && showTreesInfo) || 'Povinné pole'])
        const warningType = ref("warning")
        const warningText = ref("Některá povinná pole nejsou vyplněna")


        const computedShowRecordDialog = computed({
            set: (newValue) => {
                localShowRecordDialog.value = newValue
            }
        })

        const closeDialog = () => {
            computedShowRecordDialog.value = false
            emit('closeDialog')
        }

        const addNewActivity = async () => {
            ref(form.value.validate())

            let response = null

            if (preparedActivity.value.name && preparedActivity.value.text && latitude.value && longitude.value && preparedActivity.value.state && preparedActivity.value.user_id && preparedActivity.value.division_id) {
                const activity = {
                    title: preparedActivity.value.name,
                    text: preparedActivity.value.text,
                    latitude: latitude.value,
                    longitude: longitude.value,
                    subpage_link: preparedActivity.value.subpage_link,
                    state: preparedActivity.value.state,
                    user_id: preparedActivity.value.user_id,
                    division_id: preparedActivity.value.division_id,
                    time: new Date()
                }

                if (showTreesInfo && preparedActivity.value.wood.amount && preparedActivity.value.wood.type && preparedActivity.value.wood.averageLength && preparedActivity.value.wood.quality) {
                    activity.wood = {
                        amount: Math.round(preparedActivity.value.wood.amount),
                        type: preparedActivity.value.wood.type,
                        average_length: preparedActivity.value.wood.averageLength,
                        quality: preparedActivity.value.wood.quality
                    }
                }

                let linkResponse = null

                if (showTemporaryLink.value && temporaryLink.value.title && temporaryLink.value.text && longitudeLinkStart && latitudeLinkStart && longitudeLinkEnd && latitudeLinkEnd && temporaryLink.value.state) {
                    temporaryLink.value.longitude_start = longitudeLinkStart
                    temporaryLink.value.latitude_start = latitudeLinkStart
                    temporaryLink.value.longitude_end = longitudeLinkEnd
                    temporaryLink.value.latitude_end = latitudeLinkEnd

                    linkResponse = await shippingStore.addShipping(temporaryLink.value)
                } else if (showTemporaryLink.value && (!temporaryLink.value.title || !temporaryLink.value.text || !longitudeLinkStart || !latitudeLinkStart || !longitudeLinkEnd || !latitudeLinkEnd || !temporaryLink.value.state)) {
                    warningType.value = "warning"
                    warningText.value = "Některá povinná pole nejsou vyplněna"
                    showAlert.value = true
                    return
                }

                if (linkResponse) {
                    activity.subpage_link = linkResponse.id
                }
                response = await activityStore.addActivity(activity, division.value.id)

                if (response && linkResponse) {
                    linkResponse.activity_id = response.id
                    shippingStore.editShipping(linkResponse)
                    temporaryLink.value.title = null
                    temporaryLink.value.text = null
                    temporaryLink.value.state = null
                    temporaryLink.value.longitude_start = null
                    temporaryLink.value.latitude_start = null
                    temporaryLink.value.longitude_end = null
                    temporaryLink.value.latitude_end = null
                    temporaryLink.value.activity_id = null
                    latitudeLinkStart.value = null
                    longitudeLinkStart.value = null
                    latitudeLinkEnd.value = null
                    longitudeLinkEnd.value = null
                    temporaryLink.value = null
                    temporaryLink.value = null
                    showTemporaryLink.value = false

                }


                // check if division users list has user_id
                if (!division.value.list_id_users.includes(preparedActivity.value.user_id)) {
                    division.value.list_id_users.push(preparedActivity.value.user_id)
                }

                const divisionResponse = await divisionStore.editDivision(division.value)


                if (response) {
                    // mapStore.drawPointWithIcon(activity.longitude, activity.latitude, response)
                    mapStore.drawPointsForActivities(activities.value)


                    emit('closeDialog')


                    if (response.status === 201) {
                        warningType.value = "success"
                        warningText.value = "Úspešné přidání aktivity"
                        showAlert.value = true
                        preparedActivity.value.name = null
                        preparedActivity.value.text = null
                        latitude.value = null
                        longitude.value = null
                        preparedActivity.value.subpage_link = null
                        preparedActivity.value.division_id = null
                        preparedActivity.value.link = null
                        preparedActivity.value.state = null
                        preparedActivity.value.user_id = null
                        showTreesInfo.value = false
                        preparedActivity.value.wood.amount = null
                        preparedActivity.value.wood.type = null
                        preparedActivity.value.wood.averageLength = null
                        preparedActivity.value.wood.quality = null

                    } else {
                        warningType.value = "error"
                        warningText.value = "Něco se pokazilo"
                        showAlert.value = true
                    }
                }


            } else {
                warningType.value = "warning"
                warningText.value = "Některá povinná pole nejsou vyplněna"
                showAlert.value = true
            }

        }


        const createsShippingOrder = () => {
            temporaryLink.value = preparedShipping.value
            showTemporaryLink.value = true
        }

        const cancelTemporaryLink = () => {
            temporaryLink.value = null
            showTemporaryLink.value = false
        }

        const toggleAlert = () => {
            showAlert.value = false
        }

        const clearWoodFields = () => {
            preparedActivity.value.wood.amount = null
            preparedActivity.value.wood.type = null
            preparedActivity.value.wood.averageLength = null
            preparedActivity.value.wood.quality = null
        }

        const switchDrawing = () => {
            try {
                mapStore.prepareMapForDrawing("activity")
                warningType.value = "success"
                warningText.value = "Místo vybrané"
            } catch (e) {
                console.log(e)
                return
            }
        }

        const switchDrawingLinkStart = async () => {
            try {
                await mapStore.prepareMapForDrawing("linkStart")
                warningType.value = "success"
                warningText.value = "Místo vybrané"
            } catch (e) {
                console.log(e)
                return
            }
        }

        const switchDrawingLinkEnd = async () => {
            try {
                await mapStore.prepareMapForDrawing("linkEnd")
                warningType.value = "success"
                warningText.value = "Místo vybrané"
            } catch (e) {
                console.log(e)
                return
            }
        }

        const savePointCoordinates = async () => {
            isDrawing.value = false
            await mapStore.closeDrawingMode()
        }

        return {
            localShowRecordDialog: computedShowRecordDialog,
            closeDialog,
            users,
            getUsers,
            getUsersForSelect,
            preparedActivity,
            getActivityStateList,
            getWoodQualityList,
            addNewActivity,
            numberMask,
            showTreesInfo,
            showAlert,
            form,
            required,
            toggleAlert,
            warningType,
            warningText,
            requiredWood,
            clearWoodFields,
            isDrawing,
            switchDrawing,
            savePointCoordinates,
            longitude,
            latitude,
            divisionsList,
            createsShippingOrder,
            temporaryLink,
            preparedShipping,
            getShippingStateList,
            showTemporaryLink, longitudeLinkStart, latitudeLinkStart, longitudeLinkEnd, latitudeLinkEnd, switchDrawingLinkStart, switchDrawingLinkEnd,
            showMapAlert,
            cancelTemporaryLink
        }
    }
})

</script>
<style scoped>

.v-select:focus {
    width: 100% !important;
}

.another-section {
    background-color: #dededc;
}


.link-section {
    background-color: #dededc;
    border-radius: 20px;
    padding: 20px;
}

.sticky-section {
    position: sticky;
    top: -10px;
    z-index: 1;
    background: linear-gradient(180deg, rgba(247,247,245,1) 90%, rgba(247,247,245,0) 100%);
    padding: 20px;
}

@media only screen and (max-width: 600px) {
    .record-card {
        padding-top: 0;
        width: 100vw;
        border-radius: 0;
    }

    .sticky-section {
        top: 0;
    }
}

</style>