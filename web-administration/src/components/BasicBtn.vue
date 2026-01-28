<template>
    <v-btn elevation="0" :class="primary ? '' : 'secondary'">{{(windowWidth < Config.breakpoints.lg && shortText) ? shortText : text}} <span class="material-icons pl-1 pr-0">{{iconName}}</span></v-btn>
</template>
<script>
import {defineComponent, onMounted, ref} from "vue";
import Config from "../config";

    export default defineComponent({
        name: 'BasicBtn',
        props: {
            text: String,
            shortText: String,
            iconName: String,
            primary: Boolean,
        },


        setup(props) {

            const windowWidth = ref(window.innerWidth)

            onMounted(async () => {
                window.addEventListener('resize', () => {
                    windowWidth.value = window.innerWidth
                })

            })


            return {
                text: props.text,
                iconName: props.iconName,
                primary: props.primary,
                windowWidth,
                Config
            }
        }
    })
</script>
<style scoped>
    .v-btn {
        background-color: rgba(0,0,0,0.1);
        border: 2px solid black;
        border-radius: 25px;
    }

    .secondary {
        border: none;
    }
</style>