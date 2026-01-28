<template>
    <v-alert
        :value="showAlert"
        v-if="showAlert"
        class="custom-alert"
        closable
        :text="warningText"
        :type="warningType"
        @click="emitCloseEvent"
    ></v-alert>
</template>

<script>
export default {
    name: "CustomAlert",
    props: {
        warningText: String,
        warningType: String,
        showAlert: Boolean,
    },

    methods: {
        emitCloseEvent() {
            this.$emit("close", this.showAlert);
        },
    },
}
</script>

<style scoped>
.custom-alert {
    position: sticky;
    margin: 30px 0 10px 0;
    bottom: 2vh;
    border-radius: 20px;
}
</style>