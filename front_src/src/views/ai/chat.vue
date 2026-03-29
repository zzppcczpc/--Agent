<script setup>
import { ref, reactive, nextTick } from 'vue'
import { ElMessage } from 'element-plus'
import OAMain from '@/components/OAMain.vue'
import aiHttp from '@/api/aiHttp'
import { ChatDotRound, User, Avatar, Loading } from '@element-plus/icons-vue'

// 聊天消息列表
const messages = ref([
    {
        role: 'assistant',
        content: '您好！我是 AI 智能助手，可以帮您：\n\n1. 📖 查询公司政策（如婚假、年假、考勤制度等）\n2. 📝 协助请假申请\n3. 📊 分析考勤数据\n4. 📢 生成通知内容\n\n请问有什么可以帮您的吗？',
        timestamp: new Date()
    }
])

// 用户输入
const userInput = ref('')

// 加载状态
const loading = ref(false)

// 聊天模式：chat（问答）或 assistant（助手）
const chatMode = ref('assistant')

// 聊天容器引用
const chatContainer = ref(null)

// 滚动到底部
const scrollToBottom = () => {
    nextTick(() => {
        if (chatContainer.value) {
            chatContainer.value.scrollTop = chatContainer.value.scrollHeight
        }
    })
}

// 发送消息
const sendMessage = async () => {
    if (!userInput.value.trim()) {
        ElMessage.warning('请输入消息')
        return
    }

    // 添加用户消息
    const userMessage = {
        role: 'user',
        content: userInput.value,
        timestamp: new Date()
    }
    messages.value.push(userMessage)
    
    const currentInput = userInput.value
    userInput.value = ''
    loading.value = true
    
    scrollToBottom()

    try {
        let response
        if (chatMode.value === 'chat') {
            // 智能问答模式
            response = await aiHttp.chat(currentInput)
            console.log('Chat response:', response)
            messages.value.push({
                role: 'assistant',
                content: response.answer || response.data?.answer || '未收到回复',
                timestamp: new Date()
            })
        } else {
            // 智能助手模式
            response = await aiHttp.assistant(currentInput)
            console.log('Assistant response:', response)
            messages.value.push({
                role: 'assistant',
                content: response.response || response.data?.response || '未收到回复',
                timestamp: new Date()
            })
        }
        
        scrollToBottom()
    } catch (error) {
        console.error('AI 服务调用失败:', error)
        ElMessage.error('AI 服务调用失败：' + (error.message || '未知错误'))
        messages.value.push({
            role: 'assistant',
            content: '抱歉，我遇到了一些问题，请稍后再试。',
            timestamp: new Date()
        })
    } finally {
        loading.value = false
    }
}

// 清空对话
const clearChat = () => {
    messages.value = [
        {
            role: 'assistant',
            content: '对话已清空。有什么可以帮您的吗？',
            timestamp: new Date()
        }
    ]
}

// 快捷问题
const quickQuestions = [
    '婚假有几天？',
    '我要请婚假，从2026-03-29到2026-03-31，理由是结婚',
    '帮我查询一下我的请假记录',
    '分析一下本月的考勤情况'
]

// 点击快捷问题
const askQuickQuestion = (question) => {
    userInput.value = question
    sendMessage()
}

// 格式化时间
const formatTime = (date) => {
    const now = new Date()
    const diff = now - date
    
    if (diff < 60000) return '刚刚'
    if (diff < 3600000) return Math.floor(diff / 60000) + '分钟前'
    if (diff < 86400000) return Math.floor(diff / 3600000) + '小时前'
    
    return date.toLocaleString('zh-CN', {
        month: '2-digit',
        day: '2-digit',
        hour: '2-digit',
        minute: '2-digit'
    })
}
</script>

<template>
    <OAMain title="AI 智能助手">
        <el-card class="chat-card">
            <!-- 模式切换 -->
            <div class="mode-switch">
                <el-radio-group v-model="chatMode" size="small">
                    <el-radio-button value="assistant">
                        <el-icon><Avatar /></el-icon>
                        智能助手
                    </el-radio-button>
                    <el-radio-button value="chat">
                        <el-icon><ChatDotRound /></el-icon>
                        智能问答
                    </el-radio-button>
                </el-radio-group>
                <el-button size="small" @click="clearChat">清空对话</el-button>
            </div>

            <!-- 聊天消息区域 -->
            <div class="chat-container" ref="chatContainer">
                <div
                    v-for="(message, index) in messages"
                    :key="index"
                    :class="['message', message.role]"
                >
                    <div class="message-avatar">
                        <el-avatar v-if="message.role === 'user'" :size="36" :icon="User" />
                        <el-avatar v-else :size="36" :icon="Avatar" style="background-color: #409eff" />
                    </div>
                    <div class="message-content">
                        <div class="message-text" v-html="message.content.replace(/\n/g, '<br>')"></div>
                        <div class="message-time">{{ formatTime(message.timestamp) }}</div>
                    </div>
                </div>

                <!-- 加载中 -->
                <div v-if="loading" class="message assistant">
                    <div class="message-avatar">
                        <el-avatar :size="36" :icon="Avatar" style="background-color: #409eff" />
                    </div>
                    <div class="message-content">
                        <div class="message-text">
                            <el-icon class="is-loading"><Loading /></el-icon>
                            正在思考...
                        </div>
                    </div>
                </div>
            </div>

            <!-- 快捷问题 -->
            <div class="quick-questions" v-if="messages.length <= 1">
                <div class="quick-title">💡 快捷问题：</div>
                <el-space wrap>
                    <el-tag
                        v-for="(question, index) in quickQuestions"
                        :key="index"
                        class="quick-tag"
                        @click="askQuickQuestion(question)"
                        style="cursor: pointer"
                    >
                        {{ question }}
                    </el-tag>
                </el-space>
            </div>

            <!-- 输入区域 -->
            <div class="input-area">
                <div class="input-tips">
                    💡 提示：请假时请说明类型、日期和理由，例如："我要请婚假，从2026-03-29到2026-03-31，理由是结婚"
                </div>
                <el-input
                    v-model="userInput"
                    placeholder="输入您的问题..."
                    @keyup.enter="sendMessage"
                    :disabled="loading"
                    size="large"
                >
                    <template #append>
                        <el-button
                            :icon="ChatDotRound"
                            @click="sendMessage"
                            :loading="loading"
                            type="primary"
                        >
                            发送
                        </el-button>
                    </template>
                </el-input>
            </div>
        </el-card>
    </OAMain>
</template>

<style scoped>
.chat-card {
    height: calc(100vh - 180px);
    display: flex;
    flex-direction: column;
}

.chat-card :deep(.el-card__body) {
    height: 100%;
    display: flex;
    flex-direction: column;
    padding: 20px;
}

.mode-switch {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding-bottom: 15px;
    border-bottom: 1px solid #ebeef5;
    margin-bottom: 15px;
    flex-shrink: 0;
}

.chat-container {
    flex: 1;
    overflow-y: auto;
    padding: 20px;
    background-color: #f5f7fa;
    border-radius: 4px;
    margin-bottom: 15px;
    min-height: 0;
}

.message {
    display: flex;
    margin-bottom: 20px;
    animation: fadeIn 0.3s;
}

@keyframes fadeIn {
    from {
        opacity: 0;
        transform: translateY(10px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

.message.user {
    flex-direction: row-reverse;
}

.message-avatar {
    flex-shrink: 0;
}

.message.user .message-avatar {
    margin-left: 12px;
}

.message.assistant .message-avatar {
    margin-right: 12px;
}

.message-content {
    max-width: 70%;
}

.message.user .message-content {
    display: flex;
    flex-direction: column;
    align-items: flex-end;
}

.message-text {
    padding: 12px 16px;
    border-radius: 8px;
    line-height: 1.6;
    word-wrap: break-word;
}

.message.user .message-text {
    background-color: #409eff;
    color: white;
}

.message.assistant .message-text {
    background-color: white;
    color: #303133;
    box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
}

.message-time {
    font-size: 12px;
    color: #909399;
    margin-top: 4px;
    padding: 0 4px;
}

.quick-questions {
    padding: 15px;
    background-color: #f5f7fa;
    border-radius: 4px;
    margin-bottom: 15px;
    flex-shrink: 0;
}

.quick-title {
    font-size: 14px;
    color: #606266;
    margin-bottom: 10px;
}

.quick-tag:hover {
    opacity: 0.8;
}

.input-area {
    padding-top: 15px;
    border-top: 1px solid #ebeef5;
    flex-shrink: 0;
}

.input-tips {
    font-size: 12px;
    color: #909399;
    margin-bottom: 10px;
    padding: 8px 12px;
    background-color: #f5f7fa;
    border-radius: 4px;
    line-height: 1.5;
}

/* 滚动条样式 */
.chat-container::-webkit-scrollbar {
    width: 6px;
}

.chat-container::-webkit-scrollbar-thumb {
    background-color: #dcdfe6;
    border-radius: 3px;
}

.chat-container::-webkit-scrollbar-thumb:hover {
    background-color: #c0c4cc;
}
</style>
