<template>
    <div :class="shooting ? 'touch-action-none' : ''" style="margin: 0 auto;">
        <v-alert type="success" v-if="successful" class="mb-7 align-center photo-alert">Fotka úspěšně pořízena!</v-alert>
        <v-dialog
            scrollable
            v-model="showForm"
            width="500"
            cloasable="true"
        >
            <v-card class="pa-4 ">
                <div class="form-card">
                    <v-row>
                        <v-card-title class="text-h5 grey lighten-2">
                            Informace o dřevě
                        </v-card-title>
                    </v-row>
                    <v-row>
                        <v-card-text>
                            Máte-li další informace o dřevě, můžete je zadat do následujících polí. Pokud nemáte další informace, klikněte na tlačítko "Dokončit"
                        </v-card-text>
                    </v-row>
                    <div class="finish-btn">
                        <v-btn
                            @click="finishForm"
                        >
                            Dokončit
                        </v-btn>
                    </div>
                    <v-row justify="center" class="my-4">
                        <v-col cols="5">
                            <v-text-field
                                label="Objem dřeva (m3)"
                                v-model="volume"
                                hide-details="auto"
                            ></v-text-field>
                        </v-col>
                        <v-col cols="5">
                            <v-text-field
                                label="Délka dřeva (m)"
                                v-model="length"
                                hide-details="auto"
                            ></v-text-field>
                        </v-col>
                    </v-row>
                    <div class="mb-6">
                        <v-row>
                            <v-card-title>Typ dřeva</v-card-title>
                            <v-radio-group v-model="woodType">
                                <v-radio v-for="(value, name) in woodTypes"
                                         :key="name"
                                         :label="value"
                                         :value="name"
                                         hide-details
                                ></v-radio>
                            </v-radio-group>
                        </v-row>
                        <v-row v-if="woodType === 'jine'" class="mb-4 mr-4" justify="center">
                            <v-col cols="12">
                                <v-text-field label="Jiné: "  style="border-radius: 5px;" v-model="differentWoodType" placeholder="Jiné" />
                            </v-col>
                        </v-row>
                    </div>

                </div>
            </v-card>
        </v-dialog>
        <v-row>
            <v-col class="text-center mb-n16 mt-4">
                <v-btn id="btn-start" @click="sequenceShooting">
                    {{btnText}}
                </v-btn>
            </v-col>
        </v-row>
        <div v-if="shooting && showShootBtn" style="position:relative;width:100%">
            <video playsinline="1" class="feed"></video>
            <div class="outer-snapshot">
                <button class="snapshot" @click="takePicture"></button>
            </div>
        </div>
        <div class="gallery">
            <canvas></canvas>
        </div>
    </div>


</template>
<script>
import axios from 'axios'
import Config from "@/config";
import {useActivityStore} from "@/store/ActivityStore";
import {mapStores} from "pinia";

export default {
    name: "CameraView",

    data() {
        return {
            shooting: false,
            btnText: "Začít focení",
            filename: null,
            globalId: null,
            showForm: false,
            successful: false,
            volume: 0,
            length: 0,
            woodType: "smrk",
            differentWoodType: "",
            timestamp: null,
            woodTypes: {smrk: "Smrk", dub: "Dub", buk: "Buk", borovice: "Borovice", jine: "Jiné"},
            listOfLatitudes: [],
            listOfLongitudes: [],
            listOfAccuracies: [],
            mediaStream: null,
            showShootBtn: false,
            isActivity: false
        }
    },

    computed: {
        ...mapStores(useActivityStore)
    },

    created() {
        if (this.$route.params.activityId) {
            this.isActivity = true
            this.shooting = true
            this.btnText = "Ukončit focení"
            this.showShootBtn = true


        }

        try {
            this.init()
        } catch (e) {
            console.log(e)
        }
    },


    methods: {

        init() {
            if ('mediaDevices' in navigator && 'getUserMedia' in navigator.mediaDevices && navigator.geolocation) {
                let constraints = {
                    video: {
                        width: {
                            min: 840,
                            ideal: 1280,
                            max: 3840
                        },
                        height: {
                            min: 360,
                            ideal: 720,
                            max: 2160
                        },
                        facingMode: 'environment'
                    }
                };

                navigator.mediaDevices.getUserMedia(constraints).then(stream => {
                    const videoPlayer = document.querySelector("video")
                    videoPlayer.srcObject = stream
                    videoPlayer.play()

                    // Save the media stream so we can stop it later
                    this.mediaStream = stream
                })


                try {
                    document.documentElement.requestFullscreen()
                } catch (e) {
                    
                }

                // geo position
                navigator.geolocation.watchPosition(this.showPosition, this.errorCallback, {enableHighAccuracy: true})
            } else {
                alert("Cannot get media devices or navigator")
                this.showShootBtn = false
            }
        },

        errorCallback() {},

        showPosition(position) {
            this.listOfLatitudes.push(position.coords.latitude)
            this.listOfLongitudes.push(position.coords.longitude)
            this.listOfAccuracies.push(position.coords.accuracy)
        },

        takePicture() {
            const picture = document.querySelector("canvas")
            picture.width = document.querySelector("video").videoWidth
            picture.height = document.querySelector("video").videoHeight
            const ctx = picture.getContext("2d")
            ctx.imageSmoothingEnabled = true
            ctx.imageSmoothingQuality = "high"
            ctx.drawImage(document.querySelector("video"), 0, 0, picture.width, picture.height)
            // picture.id = this.globalId
            picture.id = this.isActivity ? this.$route.params.activityId : this.globalId
            function getCanvasBlob(picture) {
                return new Promise(function(resolve, reject) {
                    picture.toBlob(function(blob) {
                        resolve(blob)
                    }, 'image/jpeg', 1)
                })
            }

            let canvasBlob = getCanvasBlob(picture);

            if (canvasBlob.then(async function(blob) {
                const formData = new FormData();
                formData.append('file', blob, 'filename.png')
                try {
                    let response = await axios.post(Config.VITE_BACKEND_ADDRESS + "activity_upload/" + picture.id, formData)
                    // let response = await axios.post(import.meta.env.VITE_BACKEND_ADDRESS + "upload/" + picture.id, formData)
                    if (response.status === 200) {
                        return true
                    } else {
                        return false
                    }
                } catch (e) {
                    console.log(e)
                }
                // let photo = await axios.post(import.meta.env.VITE_BACKEND_ADDRESS + "upload/" + picture.id, formData)
            }, function(err) {
                console.log(err)
            })) {
                this.successful = true
                setTimeout(() => this.successful = false, 1500)
            } else {
                this.successful = false
            }
        },

        async sequenceShooting() {

            if (this.$route.params.activityId) {
                this.activityStore.selectedActivityId = this.$route.params.activityId
                this.$router.push({name: 'HomeView', params: {activityId: this.$route.params.activityId}})
            }


            this.timestamp = Math.round(+new Date()/1000)
            this.shooting = !this.shooting
            if (this.shooting) {
                scroll(0,0)
                this.btnText = "Ukončit focení"
                this.showShootBtn = true
                const response = await axios.post( import.meta.env.VITE_BACKEND_ADDRESS + "photo", {volume: 0, length: 0, type: "", timestamp: this.timestamp, lat: 0, long: 0, accuracy: 0})
                this.filename = response.data.filename
                this.globalId = response.data.id
            } else {
                scroll(0,0)
                this.btnText = "Začít focení"
                this.showForm = true
                document.exitFullscreen()

                // Stop the camera stream
                if (this.mediaStream) {
                    this.mediaStream.getTracks().forEach(track => track.stop());
                }
            }

            if (this.shooting) {
                this.init()
            }
        },

        async finishForm() {
            this.timestamp = Math.round(+new Date()/1000)
            if (this.woodType === "jine") {
                this.woodType = this.differentWoodType
            }
            let latitude = 0, longitude = 0, accuracy = 0;
            for (let i = 0; i < this.listOfLatitudes.length; i++) {
                latitude += this.listOfLatitudes[i]
                longitude += this.listOfLongitudes[i]
                accuracy += this.listOfAccuracies[i]
            }

            latitude /= this.listOfLatitudes.length
            longitude /= this.listOfLongitudes.length
            accuracy /= this.listOfAccuracies.length

            await axios.put(import.meta.env.VITE_BACKEND_ADDRESS + "photo/" + this.globalId, {volume: this.volume, length: this.length, type: this.woodType, timestamp: this.timestamp, lat: latitude ? latitude : 0, long: longitude ? longitude : 0, accuracy: accuracy ? accuracy : 0})
            this.showForm = false
            this.showShootBtn = false

        }
    }
}


</script>
<style scoped>

body {
    margin: 0 auto;
}

.touch-action-none {
    touch-action: manipulation;
}

.snapshot {
    background-color: grey;
    width: 50px;
    height: 50px;
    border-radius: 50%;
    margin: 2.5px auto 0 0;
    z-index: 9999;
    cursor: pointer;
    position: absolute;
    left: calc(50% - 25px);
}

.outer-snapshot {
    position: absolute;
    bottom: 5vh;
    left: calc(50% - 25px);
    width: 59px;
    height: 59px;
    border-radius: 50%;
    margin: auto;
    border: 2px solid red;
    z-index: 9998;
}

video {
    /* override other styles to make responsive */
    width: 100%    !important;
    height: auto   !important;
}

.camera {
    margin: 0 auto;
    text-align: center;
}

.feed {
    z-index: 1;
}

.v-btn {
    background-color: #103900 !important;
    color: #f2f2f2;
    font-size: 1.5em;
    margin-top: 8vh;
}

.finish-btn {
    background-color: white !important;
    overflow: hidden;
    position: fixed;
    width: 100%;
    padding: 1vh 0;
    bottom: 0;
    left: 0;
    text-align: center;
    z-index: 999;
}

.form-card {
    scroll: auto;
}

canvas {
    display: none;
}

#btn-start {
    z-index: 999;
}

.photo-alert {
    position: absolute;
    top: 15vh;
    left: 10vw;
    width: 80vw;
    margin: 0 auto;
    z-index: 9990;

}

@media screen and (max-height: 500px) {
    .outer-snapshot {
        bottom: calc(50% - 25px);
        margin: 0;
        left: 85%;
        right: 0;
    }
}


</style>