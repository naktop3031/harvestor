import { createRouter, createWebHistory } from 'vue-router'
import HomeView from '../views/HomeView.vue'
import CameraView from '../components/CameraView.vue'
import UserProfileView from "@/views/UserProfile.vue";
import UserStatistics from "@/views/UserStatistics.vue";
import UserManagementView from "@/views/UserManagementView.vue";
import {isAdminOrManager} from "@/main";
import DivisionsView from "@/views/DivisionsView.vue";
import {useDivisionsStore} from "@/store/DivisionsStore";
import DivisionManagementView from "@/views/DivisionManagementView.vue";
import ShipmentsView from "@/views/ShipmentsView.vue";

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
        path: '/',
        name: 'DivisionManagementView',
        component: DivisionManagementView,
    },
    {
      path: '/home/:activityId?',
      name: 'HomeView',
      component: HomeView,
      beforeEnter: checkDivision,
    },
    {
      path: '/cam/:activityId?',
      name: 'CameraView',
      component: CameraView,
      beforeEnter: checkDivision,
    },
    {
      path: '/user-profile',
      name: 'UserProfileView',
      component: UserProfileView,
    },
    {
      path: '/user-statistics',
      name: 'UserStatistics',
      component: UserStatistics,
    },
    {
      path: '/user-management',
      name: 'UserManagementView',
      component: UserManagementView,
      beforeEnter: checkAuthAdmin,
    },
    {
      path: '/shipping/:id?',
      name: 'ShipmentsView',
      component: ShipmentsView,
    },
  ]
})

function checkAuthAdmin(to, from, next) {
    const divisionsStore = useDivisionsStore()

    if (isAdminOrManager()) {
        next();
    } else {
        next('/');
    }
}

function checkDivision(to, from, next) {
    const divisionsStore = useDivisionsStore()

    if (divisionsStore.division) {
        next()
    } else {
        next('/')
    }
}

export default router
