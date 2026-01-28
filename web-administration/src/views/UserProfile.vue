<template>
    <v-container>
        <div style="height: 100vh;">
            <v-row>
                <v-col style="padding: 12vh 2vw;" cols="8">
                    <v-row>
                        <v-col cols="auto">
                            <h2>Detail uživatele</h2>
                        </v-col>
                    </v-row>
                    <v-row>
                        <v-col md="6" cols="12">
                            <v-row class="align-center">
                                <v-col cols="auto">
                                    <h3>Jméno: </h3>
                                </v-col>
                                <v-col cols="8">
                                    <v-text-field
                                        v-model="user.firstName"
                                        variant="solo"
                                        readonly
                                        hide-details
                                    >
                                    </v-text-field>
                                </v-col>
                            </v-row>
                        </v-col>
                        <v-col md="6" cols="12">
                            <v-row class="align-center">
                                <v-col cols="auto">
                                    <h3>Příjmení: </h3>
                                </v-col>
                                <v-col cols="8">
                                    <v-text-field
                                        v-model="user.lastName"
                                        variant="solo"
                                        readonly
                                        hide-details
                                    >

                                    </v-text-field>
                                </v-col>
                            </v-row>
                        </v-col>
                    </v-row>
                    <v-row>
                        <v-col cols="12">
                            <v-row class="align-center">
                                <v-col cols="auto">
                                    <h3>E-mail: </h3>
                                </v-col>
                                <v-col cols="8">
                                    <v-text-field
                                        v-model="user.email"
                                        variant="solo"
                                        readonly
                                        hide-details
                                    >
                                    </v-text-field>
                                </v-col>
                            </v-row>
                        </v-col>
                    </v-row>

                </v-col>
                <v-col class="pa-0" md="4" cols="12">
                    <div class="profile-photo">
                        <v-row class="align-center" justify="center">
                            <v-col cols="auto">
                                <v-avatar size="200">
                                    <v-img src="/src/assets/images/userPhoto.svg"></v-img>
                                </v-avatar>
                            </v-col>
                        </v-row>
                        <v-row justify="center">
                            <v-col cols="auto">
                                <BasicBtn text="Přejít na statistiky" style="border: 2px solid #496F5D;" color="rgba(73,111,93,0.2)" iconName="insert_chart" primary :to="{name: 'UserStatistics'}"></BasicBtn>
                            </v-col>
                        </v-row>
                    </div>
                </v-col>
            </v-row>
        </div>
    </v-container>
</template>
<script setup>

import {useUserStore} from "@/store/UserStore";
const userStore = useUserStore()
const { userToken } = userStore
import BasicBtn from "@/components/BasicBtn.vue";

const user = {
    firstName: userToken.family_name,
    lastName: userToken.given_name,
    email: userToken.email,
}

const name = 'UserProfileView'
</script>
<style scoped>

.v-container {
    max-width: 100vw;
    background-color: #fbfbfb;
}

.profile-photo {
    background-color: #eaeaea;
    height: 100vh;
}

.v-avatar {
    margin-top: 10vh;
}

@media (max-width: 600px) {
    .profile-photo {
        height: 50vh;
    }
}

</style>