import './assets/main.css'

import { createApp } from 'vue'
import { createPinia } from 'pinia'

import App from './App.vue'
import router from './router'

import { plugin as FormKitPlugin, defaultConfig } from "@formkit/vue"
const app = createApp(App)

app.use(createPinia())
app.use(router)
app.use(FormKitPlugin, defaultConfig)
app.mount('#app')
