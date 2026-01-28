<template>
    <v-app>
        <TopBar />
        <v-main>
            <router-view/>
        </v-main>
    </v-app>
</template>

<script lang="ts">
import { defineComponent } from 'vue'
import TopBar from "@/components/TopBar.vue";
import {useUserStore} from "@/store/UserStore";

export default defineComponent({
  name: 'App',
    components: {
      TopBar
    },


    data () {
    return {
      //
    }
  },
})
</script>
<style>
.ol-overlaycontainer-stopevent {
    text-align: right;
    right: 1vh;
    top: 85vh;
}

#app-bar {
    position: absolute !important;
    z-index: 999;
    width: 100%;
}

.pointer-cursor {
    cursor: pointer;
}


</style>
