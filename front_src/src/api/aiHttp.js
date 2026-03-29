import axios from "axios"
import { useAuthStore } from "@/stores/auth"

// 创建专门用于 AI 请求的 axios 实例（超时时间更长）
const aiInstance = axios.create({
    baseURL: import.meta.env.VITE_BASE_URL,
    timeout: 60000  // AI 请求需要更长时间，设置为 60 秒
})

// 添加请求拦截器，携带 token
aiInstance.interceptors.request.use((config) => {
    const authStore = useAuthStore()
    const token = authStore.token
    if (token) {
        config.headers.Authorization = "JWT " + token
    }
    return config
})

// AI 请求的封装
const aiRequest = async (path, data) => {
    try {
        const result = await aiInstance.post(path, data)
        return result.data
    } catch (err) {
        console.error('AI 请求错误:', err)
        if (err.response?.data?.detail) {
            throw new Error(err.response.data.detail)
        } else if (err.response?.data?.error) {
            throw new Error(err.response.data.error)
        } else if (err.code === 'ECONNABORTED') {
            throw new Error('请求超时，请稍后重试')
        } else {
            throw new Error('AI 服务暂时不可用')
        }
    }
}

export default {
    // AI 智能问答
    chat(message) {
        return aiRequest("/ai/chat", { message })
    },
    
    // AI 智能助手
    assistant(message) {
        return aiRequest("/ai/assistant", { message })
    }
}
