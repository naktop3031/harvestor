import axios from 'axios'

export const api = axios.create({
    baseURL: 'https://a980-195-113-216-45.eu.ngrok.io/',
    timeout: 1000,
    headers: {
        'Content-Type': 'application/json',
        'Access-Control-Allow-Origin': '*',
    },
})

export default class Utils {
    static currentDate = () => {
        const date = new Date()
        const day = date.getDate()
        const month = date.getMonth() + 1
        const year = date.getFullYear()

        const hours = date.getHours()
        const minutes = date.getMinutes()
        const seconds = date.getSeconds()
        const formattedTime = hours + ':' + minutes + ':' + seconds

        const finalDate = year + '-' + month + '-' + day + ' ' + formattedTime
        return finalDate.toString()
    }
}