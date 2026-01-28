<template>
    <v-card v-if="activity" class="detail-card pa-0">
        <CustomConfirmDialog
            v-if="showConfirmDialog"
            :model="showConfirmDialog"
            @yes="confirmedAction"
            @no="() => showConfirmDialog = false"
            title="Dokončit zmenu aktivity?"
            :yesPrimary="false"
            :noPrimary="true"
            yesColor="green"
            noColor="gray"
        >
            </CustomConfirmDialog>
        <CustomConfirmDialog
            v-if="showDeletePhotosDialog"
            :model="showDeletePhotosDialog"
            @yes="deletePhotos"
            @no="() => showDeletePhotosDialog = false"
            title="Opravdu odstranit?"
            :yesPrimary="false"
            :noPrimary="true"
            yesColor="red"
            noColor="gray"
        >
        </CustomConfirmDialog>
        <div class="sticky-section">
            <v-row no-gutters justify="end">
                <v-col cols="auto" class="pa-0">
                    <span style="cursor: pointer; font-size: 2em;" @click="$emit('closeDetail')" class="material-icons pr-0">arrow_circle_left</span>
                </v-col>
            </v-row>
            <v-row no-gutters justify-md="space-between" justify="center" class="align-center">
                <v-col cols="auto" class="pt-0">
                    <v-row>
                        <v-col cols="auto" class="pt-0">
                            <h2>Detail aktivity</h2>
                        </v-col>
                    </v-row>
                    <v-row no-gutters>
                        <v-col cols="auto">
                            <p>{{activity.datetime}}</p>
                        </v-col>
                    </v-row>
                </v-col>
                <v-col cols="auto" class="pt-md-0  pl-md-0 pl-4 pt-3">
                    <BasicBtn v-if="!editingActivity" @click="editActivity" short-text="upravit" text="upravit aktivitu" icon-name="edit" :primary="true"></BasicBtn>
                    <BasicBtn style="background-color: #77dc77;" v-if="editingActivity" @click="saveEditedActivity" text="uložit" icon-name="save" :primary="true"></BasicBtn>
                    <BasicBtn v-if="editingActivity" class="ml-md-2 ml-4" @click="cancelEditedActivity" text="zrušit" icon-name="close" :primary="false"></BasicBtn>
                </v-col>
            </v-row>

        </div>
        <v-form ref="form" style="padding: 20px 20px 0 40px;">
            <v-row>
                <v-col v-if="!editingActivity || !isAdminOrManager()" cols="auto" class="pb-0">
                    <h2>{{activity.title}}</h2>
                </v-col>
                <v-col class="pb-0" v-else-if="isAdminOrManager()" cols="11" md="11">
                    <v-text-field
                        v-model="copiedActivity.title"
                        label="Nadpis*"
                        required
                        :rules="required"
                        variant="underlined"
                    />
                </v-col>
            </v-row>
            <v-row class="align-center">
                <v-col class="pr-0" cols="auto">
                    <h3>Stav</h3>
                </v-col>
                <v-col v-if="!editingActivity" cols="auto">
                    <v-card class="pa-3 py-2 card-radius">
                        <p>{{activity.state}}</p>
                    </v-card>
                </v-col>
                <v-col class="py-0" cols="11" md="6"  v-else>
                    <v-select
                        v-model="copiedActivity.state"
                        variant="underlined"
                        label="Stav aktivity*"
                        :items="getActivityStateList"
                        required
                        :rules="required"
                    ></v-select>
                </v-col>
                <v-col class="pr-0" cols="auto">
                    <v-row v-if="isAdminOrManager() && getUsersForSelect" class="align-center">
                        <v-col cols="auto">
                            <h3>Vedúci</h3>
                        </v-col>
                        <v-col cols="auto">
                            <v-card v-if="(!editingActivity || !isAdminOrManager()) && activity.user" class="pa-3 py-2 card-radius">
                                <p>{{getSelectedUserName().title}}</p>
                            </v-card>
                            <v-select
                                v-else-if="isAdminOrManager()"
                                v-model="selectedUser"
                                variant="underlined"
                                item-text="title"
                                item-value="value"
                                label="Zodpovědný pracovník*"
                                :items="getUsersForSelect"
                                required
                                :rules="required"
                            ></v-select>
                        </v-col>
                    </v-row>
                </v-col>
            </v-row>
            <v-row class="align-center pb-0">
                <v-col class="pb-0 pr-0" cols="auto">
                    <h3>Lokace</h3>
                </v-col>
                <v-col v-if="!editingActivity || !isAdminOrManager()" cols="auto" class="pa-0">
                    <v-tooltip location="top" text="Lokace aktivity">
                        <template v-slot:activator="{ props }">
                            <v-btn @click="recenterToLocality" style="border-radius: 50px;" v-bind="props" class="pa-0 mt-3" variant="plain">
                                <span class="material-icons pa-0">my_location</span>
                            </v-btn>
                        </template>
                    </v-tooltip>
                </v-col>
                <v-col v-if="!editingActivity || !isAdminOrManager()" cols="auto" class="pb-0">
                    <v-card style="width: auto !important;" class="pa-3 py-2 card-radius">
                        <v-col class="pb-1" cols="auto">
                            <p>Longitude: {{activity.longitude}}</p>
                        </v-col>
                        <v-col class="pt-1" cols="auto">
                            <p>Latitude: {{activity.latitude}}</p>
                        </v-col>
                    </v-card>
                </v-col>
                <v-col v-else-if="isAdminOrManager()">
                    <v-col
                        class="py-0"
                        cols="12"
                        md="8"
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
                        class="py-0"
                        cols="12"
                        md="8"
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
                    <v-col>
                        <BasicBtn text="vybrat" @click="switchDrawing"  icon-name="gps_fixed"></BasicBtn>
                    </v-col>
                </v-col>

            </v-row>
            <v-card v-if="activity.subpage_link || editingActivity" class="link-section">
                <v-row justify="start" class="align-center pb-0">
                    <v-col cols="12">
                        <h3>Odkaz na expedici</h3>
                    </v-col>
                    <v-col v-if="activity.subpage_link" cols="auto">
                        <v-card v-if="activity.subpage_link" class="pa-3 py-2 card-radius">
                            <p>{{ currentHost + (currentPort ? ":" + currentPort : '') + "/shipping/" + activity.subpage_link}}</p>
                        </v-card>
                    </v-col>
                    <v-col class="py-0" v-if="isAdminOrManager() && !activity.subpage_link" cols="12" md="9">
                        <v-row v-if="!showTemporaryLink && editingActivity">
                            <v-col cols="auto">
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
                                <v-col cols="auto" class=" pr-1">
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
                    </v-col>
                    <v-col v-if="!editingActivity && activity.subpage_link" class="px-0" cols="auto">
                        <v-tooltip location="top" text="Kopírovat">
                            <template v-slot:activator="{ props }">
                                <v-btn style="border-radius: 50px;" v-bind="props" class="pa-0" variant="plain" @click="copyToClipboard">
                                    <span class="material-icons pa-0 pt-1">content_copy</span>
                                </v-btn>
                            </template>
                        </v-tooltip>
                    </v-col>
                    <v-col  v-if="!editingActivity && activity.subpage_link" class="px-0" cols="auto">
                        <v-tooltip location="top" text="Otevřít v nové kartě">
                            <template v-slot:activator="{ props }">
                                <v-btn style="border-radius: 50px;" v-bind="props" class="pa-0" variant="plain" @click="openInNewWindow">
                                    <span class="material-icons pa-0 pt-1">open_in_new</span>
                                </v-btn>
                            </template>
                        </v-tooltip>
                    </v-col>
                </v-row>
            </v-card>
            <div v-if="(activity.wood && (activity.wood.amount && activity.wood.average_length && activity.wood.type && activity.wood.quality)) || (editingActivity && isAdminOrManager())" class="wood-style card-radius">
                <v-row justify="start" class="align-center pb-0">
                    <v-col class="pb-0">
                        <h2 style="text-transform: uppercase;">Informace o dřevě</h2>
                    </v-col>
                </v-row>
                <v-row>
                    <v-col v-if="activity.wood.amount || editingActivity" :cols=" editingActivity ? '12' : 'auto'">
                        <v-row class="align-center">
                            <v-col cols="auto" class="pr-0">
                                <h3>Počet kusů</h3>
                            </v-col>
                            <v-col v-if="!editingActivity" cols="auto">
                                <v-card class="pa-3 py-2 card-radius">
                                    <p>{{activity.wood.amount}}</p>
                                </v-card>
                            </v-col>
                            <v-col class="py-0" cols="12" sm="7" v-else-if="isAdminOrManager()">
                                <v-text-field
                                    v-model="copiedActivity.wood.amount"
                                    variant="underlined"
                                    label="Počet stromů*"
                                    type="number"
                                    :rules="requiredWood"
                                ></v-text-field>
                            </v-col>
                        </v-row>
                    </v-col>
                    <v-col v-if="activity.wood.type || editingActivity || !isAdminOrManager()" :cols=" editingActivity ? '12' : 'auto'">
                        <v-row class="align-center">
                            <v-col cols="auto" class="pr-0">
                                <h3>Typ</h3>
                            </v-col>
                            <v-col v-if="!editingActivity" cols="auto">
                                <v-card class="pa-3 py-2 card-radius">
                                    <p>{{activity.wood.type}}</p>
                                </v-card>
                            </v-col>
                            <v-col class="py-0" cols="12" sm="6" v-else-if="isAdminOrManager()">
                                <v-text-field
                                    v-model="copiedActivity.wood.type"
                                    variant="underlined"
                                    label="Typ stromu*"
                                    :rules="requiredWood"
                                ></v-text-field>
                            </v-col>
                        </v-row>
                    </v-col>
                    <v-col v-if="activity.wood.average_length || editingActivity || !isAdminOrManager()" :cols=" editingActivity ? '12' : 'auto'">
                        <v-row class="align-center">
                            <v-col cols="auto" class="pr-0">
                                <h3>Průmerná délka</h3>
                            </v-col>
                            <v-col v-if="!editingActivity" cols="auto">
                                <v-card class="pa-3 py-2 card-radius">
                                    <p>{{activity.wood.average_length}}</p>
                                </v-card>
                            </v-col>
                            <v-col class="py-0" cols="12" sm="6" v-else-if="isAdminOrManager()">
                                <v-text-field
                                    v-model="copiedActivity.wood.average_length"
                                    variant="underlined"
                                    type="number"
                                    label="Průměrná délka stromu (metre)*"
                                    :rules="requiredWood"
                                >
                                </v-text-field>
                            </v-col>
                        </v-row>
                    </v-col>
                    <v-col v-if="activity.wood.quality || editingActivity || !isAdminOrManager()" :cols=" editingActivity ? '12' : 'auto'">
                        <v-row class="align-center">
                            <v-col cols="auto" class="pr-0">
                                <h3>Kvalita</h3>
                            </v-col>
                            <v-col v-if="!editingActivity" cols="auto">
                                <v-card class="pa-3 py-2 card-radius">
                                    <p>{{activity.wood.quality}}</p>
                                </v-card>
                            </v-col>
                            <v-col class="py-0" cols="12" sm="6" md="5" v-else-if="isAdminOrManager()">
                                <v-select
                                    v-model="copiedActivity.wood.quality"
                                    variant="underlined"
                                    type="number"
                                    label="Kvalita stromu*"
                                    :rules="requiredWood"
                                    :items="getWoodQualityList"
                                >
                                </v-select>
                            </v-col>
                        </v-row>
                    </v-col>
                </v-row>
            </div>

            <v-row>
                <v-col class="pb-0">
                    <h3>Poznámky</h3>
                </v-col>
            </v-row>
            <v-row>
                <v-col v-if="!editingActivity || !isAdminOrManager()" class="pt-0">
                    <v-card class="pa-3 py-2 card-radius">
                        <p>{{activity.text}}</p>
                    </v-card>
                </v-col>
                <v-col v-else-if="isAdminOrManager()">
                    <v-textarea
                        v-model="copiedActivity.text"
                        variant="underlined"
                        label="Poznámky"
                        rows="3"
                    ></v-textarea>
                </v-col>
            </v-row>
        </v-form>

        <v-row>
            <v-col class="ml-10 pb-0 pt-4">
                <h3>Fotografie</h3>
            </v-col>
        </v-row>
        <div style="margin-left: 40px; margin-right: 16px;">
            <v-row>
                <v-col v-for="photo in activity.photos" cols="4">
                    <div class="photo-container">
                        <div @click="deletingPhotoMode ? selectPhoto(activity.id, photo) : openImage(activity.id, photo)" :class="selectedPhotos.find(item => item === photo) ? 'selected-photo' : ''">
                        </div>
                        <v-img @click="deletingPhotoMode ? selectPhoto(activity.id, photo) : openImage(activity.id, photo)" :src="getImage(activity.id, photo)" class="image-class" cover></v-img>
                    </div>
                </v-col>
            </v-row>
        </div>
        <v-row class="py-4" justify="end">
            <v-col cols="auto">
                <BasicBtn @click="() => deletingPhotoMode = true" v-if="!deletingPhotoMode && activity.photos?.length !== 0" color="red" short-text="Vymazat" text="Vymazat fotky" icon-name="delete"><span class="material-icons">photo_camera</span></BasicBtn>
                <BasicBtn v-if="deletingPhotoMode" class="mr-4" color="red" short-text="Potvrdit" text="Potvrdit vymazani" @click="attemptToDeletePhotos" icon-name="delete_forever"><span class="material-icons">delete</span></BasicBtn>
            </v-col>
            <v-col v-if="!editingActivity" cols="auto">
                <BasicBtn :to="{name: 'CameraView', params: { activityId: activity.id }}" short-text="Vyfotit" text="Vyfotit fotku" icon-name="photo_camera" class="mr-4"><span class="material-icons">photo_camera</span></BasicBtn>
            </v-col>
        </v-row>
        <CustomAlert class="mx-4 ml-10" :showAlert="showAlert" :warningText="warningText" :warningType="warningType" />
    </v-card>
</template>
<script>
import {computed, defineComponent, onBeforeMount, onMounted, ref, watch} from 'vue'
import {useUserStore} from "@/store/UserStore";
import {useActivityStore} from "@/store/ActivityStore";
import {storeToRefs} from "pinia";
import BasicBtn from "@/components/BasicBtn.vue";
import CustomAlert from "@/components/CustomAlert.vue";
import Utils from "@/utils";
import CustomConfirmDialog from "@/components/CustomConfirmDialog.vue";
import Config from "@/config";
import {useMapStore} from "@/store/MapStore";
import {fromLonLat} from "ol/proj";
import {isAdminOrManager, keycloak} from "@/main";
import {useRoute} from "vue-router";
import {useDivisionsStore} from "@/store/DivisionsStore";
import {useShippingsStore} from "@/store/ShippingStore";
import {Vector} from "ol/layer";
import {Icon, Style} from "ol/style";

export default defineComponent({
    name: 'DetailDialog',

    components: {
        BasicBtn,
        CustomAlert,
        CustomConfirmDialog
    },


    setup(props, { emit, refs }) {
        const copiedActivity = ref(null)
        const selectedUser = ref(null)

        const currentHost = ref(window.location.hostname)
        const currentPort = ref(window.location.port)


        const userStore = useUserStore()
        const { users, getUsersForSelect } = storeToRefs(userStore)

        const divisionsStore = useDivisionsStore()
        const {division} = storeToRefs(divisionsStore)

        const selectedPhotos = ref([])

        const temporaryLink = ref(null)
        const showTemporaryLink = ref(false)

        const shippingStore = useShippingsStore()
        const { shippings, preparedShipping, getShippingStateList } = storeToRefs(shippingStore)

        const route = useRoute()

        const mapStore = useMapStore()
        let { map, vector, raster, latitude, longitude, longitudeLinkStart, latitudeLinkStart, longitudeLinkEnd, latitudeLinkEnd, showMapAlert } = storeToRefs(mapStore)


        const activityStore = useActivityStore()
        const { getActivityStateList, getWoodQualityList, editingActivity, selectedActivityId, activity, activities} = storeToRefs(activityStore)

        watch(() => selectedActivityId.value, () => {
                loadData()
        })


        onMounted(() => {

            window.addEventListener('resize', () => {
                windowWidth.value = window.innerWidth
            })
            loadData()
        })

        const selectPhoto = (id, photo) => {
            if (selectedPhotos.value.find(item => item === photo)) {
                selectedPhotos.value = selectedPhotos.value.filter(item => item !== photo)
            } else {
                selectedPhotos.value.push(photo)
            }
        }

        const createsShippingOrder = () => {
            temporaryLink.value = preparedShipping.value
            showTemporaryLink.value = true
        }

        const loadData = () => {
            if (isAdminOrManager()) {
                Promise.all([userStore.fetchAllUsers(), activityStore.fetchActivityById(selectedActivityId.value ? selectedActivityId.value : route.params.activityId, division.value.id).then(() => {
                    activity.value.user = users.value.find(user => (user.id === activity.value.user_id))

                    selectedUser.value = {
                        title: activity.value.user.firstName + ' ' + activity.value.user.lastName,
                        value: activity.value.user_id
                    }

                    if (activity.value.wood) {
                        if (activity.value.wood.amount === 0) activity.value.wood.amount = null
                        if (activity.value.wood.average_length === 0) activity.value.wood.average_length = null
                        if (activity.value.wood.quality === "") activity.value.wood.quality = null
                        if (activity.value.wood.type === "") activity.value.wood.type = null
                    }

                    if (activity.value.wood.amount === 0) activity.value.wood.amount = null
                    if (activity.value.wood.average_length === 0) activity.value.wood.average_length = null
                    if (activity.value.wood.quality === "") activity.value.wood.quality = null
                    if (activity.value.wood.type === "") activity.value.wood.type = null

                })])
            } else {
                activityStore.fetchActivityById(selectedActivityId.value ? selectedActivityId.value : route.params.activityId, division.value.id).then(() => {
                    // activity.value.user = users.value.find(user => user.id === activity.user_id)
                    // selectedUser.value = {
                    //     title: activity.value.user.firstName + ' ' + activity.value.user.lastName,
                    //     value: activity.value.user_id
                    // }

                    if (activity.value.wood) {
                        if (activity.value.wood.amount === 0) activity.value.wood.amount = null
                        if (activity.value.wood.average_length === 0) activity.value.wood.average_length = null
                        if (activity.value.wood.quality === "") activity.value.wood.quality = null
                        if (activity.value.wood.type === "") activity.value.wood.type = null
                    }

                    if (activity.value.wood.amount === 0) activity.value.wood.amount = null
                    if (activity.value.wood.average_length === 0) activity.value.wood.average_length = null
                    if (activity.value.wood.quality === "") activity.value.wood.quality = null
                    if (activity.value.wood.type === "") activity.value.wood.type = null

                })
            }
        }


        const getImage = (id, photo) => {
            return Config.VITE_BACKEND_ADDRESS + 'activity_photos/' + id + "/" + photo
        }


        // defined variables
        const showAlert = ref(false)
        const form = ref(null)
        const required = ref([value => !!value || 'Povinné pole'])
        const showTreesInfo = ref(false)
        const requiredWood = ref([value => (!!value && showTreesInfo)
            || 'Povinné pole'])
        const warningType = ref("warning")
        const warningText = ref("Některá povinná pole nejsou vyplněna")
        const editConfirmed = ref(false)
        const showConfirmDialog = ref(false)
        const showDeletePhotosDialog = ref(false)
        const windowWidth = ref(window.innerWidth)
        const linkResponse = ref(null)
        const deletingPhotoMode = ref(false)

        const toggleAlert = () => {
            showAlert.value = false
        }


        const editActivity = () => {
            // deep copy needs to be for object and for it's subobjects too
            copiedActivity.value = {...activity.value}
            longitude.value = copiedActivity.value.longitude
            latitude.value = copiedActivity.value.latitude
            copiedActivity.value.wood = {...activity.value.wood}
            editingActivity.value = true
        }

        const getSelectedUserName = () => {
            if (activity.value.user) {
                return {title: activity.value.user.firstName + ' ' + activity.value.user.lastName, value: activity.value.user.id}
            }
        }

        const raiseAlert = (type, text) => {
            warningType.value = type
            warningText.value = text
            showAlert.value = true
            setTimeout(() => {
                showAlert.value = false
            }, 3000)
        }

        const recenterToLocality = () => {
            mapStore.recenterToLocalityRight(windowWidth.value, activity.value.longitude, activity.value.latitude)
        }

        const saveEditedActivity = async () => {
            ref(form.value.validate())

            if (!isAdminOrManager()) {
                copiedActivity.value.user = userStore.getUserById(keycloak.idTokenParsed.sub)
                copiedActivity.value.user_id = keycloak.idTokenParsed.sub
            }

            if ((selectedUser.value && copiedActivity.value.title && copiedActivity.value.state && latitude && longitude) || !isAdminOrManager()) {
                // deletes datetime and date because they were made on frontend
                delete copiedActivity.value.datetime
                delete copiedActivity.value.date
                copiedActivity.value.time = new Date().toISOString()
                copiedActivity.value.user = userStore.getUserById(copiedActivity.value.user_id)

                if (copiedActivity.value.wood.amount && copiedActivity.value.wood.type && copiedActivity.value.wood.averageLength && copiedActivity.value.wood.quality) {
                    copiedActivity.value.wood = {
                        amount: copiedActivity.value.wood.amount,
                        type: copiedActivity.value.wood.type,
                        average_length: copiedActivity.value.wood.average_length,
                        quality: copiedActivity.value.wood.quality,
                    }
                }



                if (showTemporaryLink.value && temporaryLink.value.title && temporaryLink.value.text && longitudeLinkStart && latitudeLinkStart && longitudeLinkEnd && latitudeLinkEnd && temporaryLink.value.state) {

                    temporaryLink.value.longitude_start = longitudeLinkStart
                    temporaryLink.value.latitude_start = latitudeLinkStart
                    temporaryLink.value.longitude_end = longitudeLinkEnd
                    temporaryLink.value.latitude_end = latitudeLinkEnd

                    linkResponse.value = await shippingStore.addShipping(temporaryLink.value)
                } else if (showTemporaryLink.value && (!temporaryLink.value.title || !temporaryLink.value.text || !longitudeLinkStart || !latitudeLinkStart || !longitudeLinkEnd || !latitudeLinkEnd || !temporaryLink.value.state)) {
                    raiseAlert("warning", "Některá povinná pole nejsou vyplněna")
                    return
                }

                if (linkResponse.value) {
                    copiedActivity.value.subpage_link = linkResponse.value.id
                }

                showConfirmDialog.value = true
            } else {
                raiseAlert("warning", "Některá povinná pole nejsou vyplněna")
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

        const cancelTemporaryLink = () => {
            temporaryLink.value = null
            showTemporaryLink.value = false
        }

        const attemptToDeletePhotos = () => {
            deletingPhotoMode.value = false

            if (selectedPhotos.value.length !== 0) {
                showDeletePhotosDialog.value = true
            }
        }

        const deletePhotos = () => {
            try {
                selectedPhotos.value.map(async photo => {
                    const response = await activityStore.deletePhoto(photo, activity.value.id)
                    activity.value.photos = activity.value.photos.filter(item => item !== photo)
                })
                selectedPhotos.value = []
                showDeletePhotosDialog.value = false
                raiseAlert("success", "Fotografie byly úspěšně smazány")
            } catch (e) {
                console.log(e)
            }
        }

        const switchDrawing = async () => {
            try {
                await mapStore.prepareMapForDrawing("activity")
                warningType.value = "success"
                warningText.value = "Místo vybrané"
            } catch (e) {
                console.log(e)
                return
            }
        }

        const confirmedAction = async () => {
            try {
                // because of the nature of v-select it must check if there is object which value is user
                if (selectedUser?.value?.value) {
                    selectedUser.value = selectedUser.value.value
                }
                editConfirmed.value = true
                showConfirmDialog.value = false
                copiedActivity.value.user_id = selectedUser.value
                copiedActivity.value.user = userStore.getUserById(selectedUser.value)
                copiedActivity.value.longitude = longitude.value
                copiedActivity.value.latitude = latitude.value


                // has to check if there is not newly created activity edited. if so it replace _id for id
                if (copiedActivity.value._id) {
                    copiedActivity.value.id = copiedActivity.value._id
                }

                if (!isAdminOrManager()) {
                    copiedActivity.value.user_id = keycloak.idTokenParsed.sub
                }


                const response = await activityStore.finishEditActivity(copiedActivity.value)

                if (response?.subpage_link && linkResponse.value) {
                    linkResponse.value.activity_id = response.id
                    await shippingStore.editShipping(linkResponse.value)
                    temporaryLink.value = null
                    showTemporaryLink.value = false
                }

                response.user = userStore.getUserById(selectedUser.value)

                const getForestIconStyle = () => {
                    const canvas = document.createElement('canvas');
                    const context = canvas.getContext('2d');
                    canvas.width = 50; // Set the width of the canvas
                    canvas.height = 50; // Set the height of the canvas

                    // Draw the circle
                    context.beginPath();
                    context.arc(25, 25, 20, 0, 2 * Math.PI);
                    context.fillStyle = 'rgba(235, 235, 235, 0.8)';
                    context.fill();
                    context.strokeStyle = 'rgba(150, 150, 150, 0.8)';
                    context.lineWidth = 1;
                    context.stroke();

                    // Draw the icon
                    const icon = new Image();
                    icon.src = "../src/assets/images/forestIcon.png";

                    icon.onload = function () {
                      context.drawImage(icon, 12.5, 12.5, 25, 25);
                    };

                    // Define the default style with the canvas as the source
                    const defaultStyle = new Style({
                        image: new Icon({
                            img: canvas,
                            imgSize: [canvas.width, canvas.height],
                            anchor: [0.5, 0.5],
                            anchorXUnits: 'fraction',
                            anchorYUnits: 'fraction',
                            scale: 1,
                        }),
                    });

                  return defaultStyle;
                }

                // remove old activity from map and add new one
                map.value.getLayers().forEach((layer) => {
                    if (layer instanceof Vector) {
                        const vectorSource = layer.getSource();
                        vectorSource.forEachFeature((feature) => {
                            const defaultStyle = getForestIconStyle(); // Define your default style function
                            feature.setStyle(defaultStyle);
                        });
                    }
                });

                mapStore.drawPointsForActivities(activities.value)
                activity.value = response
                editingActivity.value = false
                raiseAlert("success", "Aktivita byla úspěšne změnená")
            } catch (e) {
                console.log(e)
            }

        }
        const openInNewWindow = () => {
            if (currentHost.value.includes('localhost')) {
                currentHost.value = 'http://localhost'
            }
            window.open(currentHost.value + (currentPort.value ? ':' + currentPort.value : '') + '/shipping/' + activity.value.subpage_link, '_blank')
        }

        const openImage = (id, photo) => {
            window.open(Config.VITE_BACKEND_ADDRESS + 'activity_photos/' + id + "/" + photo, '_blank')
        }

        const copyToClipboard = async () => {
            let item = new ClipboardItem({
                "text/plain": new Blob([ currentHost.value + (currentPort.value ? ":" + currentPort.value : '') + "/shipping/" + activity.value.subpage_link], { type: "text/plain" })
            })
            navigator.clipboard.write([item]).then(function() {
                raiseAlert("success", "Odkaz byl zkopírován")
            }).catch(function(error) {
                console.error("Nepodařilo se skopírovat:", error);
            })
        }

        const cancelEditedActivity = () => {
            copiedActivity.value = activity.value
            editingActivity.value = false
        }

        const attemptToClose = () => {
            if (editingActivity.value) {
                showEditWarning()
            } else {
                emit('closeDetail')
            }
        }

        const showEditWarning = () => {
            warningType.value = "warning"
            warningText.value = "Nejdříve musíte uložit nebo zrušit změny"
            showAlert.value = true
            setTimeout(() => {
                showAlert.value = false
            }, 3000)
        }

        return {
            activity,
            users,
            getUsersForSelect,
            getActivityStateList,
            getWoodQualityList,
            form,
            required,
            requiredWood,
            toggleAlert,
            showAlert,
            warningType,
            warningText,
            editActivity,
            editingActivity,
            copiedActivity,
            cancelEditedActivity,
            saveEditedActivity,
            showTreesInfo,
            showConfirmDialog,
            showDeletePhotosDialog,
            editConfirmed,
            confirmedAction,
            selectedUser,
            openInNewWindow,
            copyToClipboard,
            recenterToLocality,
            windowWidth,
            attemptToClose,
            keycloak,
            getSelectedUserName,
            isAdminOrManager,
            getImage,
            selectPhoto,
            selectedPhotos,
            attemptToDeletePhotos,
            deletePhotos,
            currentHost,
            currentPort,
            temporaryLink,
            showTemporaryLink,
            createsShippingOrder,
            preparedShipping,
            latitude, longitude, longitudeLinkStart, latitudeLinkStart, longitudeLinkEnd, latitudeLinkEnd, showMapAlert,
            switchDrawingLinkStart,
            switchDrawingLinkEnd,
            cancelTemporaryLink,
            getShippingStateList,
            deletingPhotoMode,
            openImage,
            switchDrawing
        }
    }
})

</script>
<style scoped>

.detail-card {
    margin-top: 6.9vh;
    background-color: #F7F7F5;
    border-radius: 0 25px 0 0;
    overflow-y: scroll;
    padding: 10px;
    z-index: 10 !important;
    width: 40vw;
    max-width: 500px;
    margin-left: -25px;
    height: 87.7vh;
}

.sticky-section {
    position: sticky;
    top: 0;
    z-index: 5;
    background: linear-gradient(180deg, rgb(230, 230, 230) 90%, rgba(196, 196, 194, 0) 100%);
    padding: 20px 20px 20px 40px;
}

.card-radius {
    border-radius: 8px;
}

.photo-container {
    position: relative;
}

.selected-photo {
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    border-radius: 8px;
    cursor: pointer;
    z-index: 2 !important;
    background-color: rgba(255,255,255,0.6);
    transition: all 0.3s ease-in-out;
    background-image: url("../src/assets/images/priority.svg");
}

.link-section {
    background-color: #dededc;
    border-radius: 20px;
    padding: 20px;
    margin: 30px 0 10px 0;
}

.image-class {
    border-radius: 8px;
    cursor: pointer;
    position: relative;
    z-index: 1 !important;
    top: 0;
}

.wood-style {
    background-color: rgb(230, 230, 230);
    padding: 20px;
    margin: 30px 0;
}

.v-alert {
    z-index: 3 !important;
}

@media only screen and (max-width: 600px) {
    .detail-card {
        margin-top: 5.3vh;
        position: absolute;
        top: 0;
        left: 25px;
        z-index: 9999 !important;
        width: 100vw;
        border-radius: 0;
    }

    .sticky-section {
        padding: 20px;
    }
}

</style>