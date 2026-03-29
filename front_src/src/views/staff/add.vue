<script setup name="staffadd">
import { ref, reactive, computed, onMounted } from 'vue';
import staffHttp from '@/api/staffHttp';
import { useRouter } from 'vue-router';
import OAMain from "@/components/OAMain.vue"
import {useAuthStore} from "@/stores/auth"
import { ElMessage } from 'element-plus';


const router = useRouter();
const authStore = useAuthStore()

// 判断是否是董事会成员
const isBoarder = computed(() => authStore.user.department.name === '董事会')

// 部门列表
const departments = ref([])

// 只有部门的leader可以给本部门新增员工
let staffForm = reactive({
    email: "",
    password: "",
    realname: "",
    department_id: authStore.user.department.id,
});
const formRef = ref()
let rules = reactive({
    email: [{required: true, message: "请输入邮箱！", trigger: 'blur'}],
    password: [{required: true, message: "请输入密码！", trigger: 'blur'}],
    realname: [{required: true, message: "请输入真实姓名！", trigger: 'blur'}],
    department_id: [{required: true, message: "请选择部门！", trigger: 'change'}],
})

// 加载部门列表
onMounted(async () => {
    if(isBoarder.value){
        try{
            const result = await staffHttp.getDepartments()
            console.log('部门列表数据:', result)
            // 如果返回的是分页数据 {results: [...]}，需要取 results
            departments.value = result.results || result
        }catch(error){
            console.error('加载部门列表失败:', error)
            ElMessage.error('加载部门列表失败')
        }
    }
})

const onSubmit = () => {
    formRef.value.validate(async (valid, fields) => {
        if(valid){
            try{
                await staffHttp.addStaff(staffForm.realname, staffForm.email, staffForm.password, staffForm.department_id)
                ElMessage.success('员工添加成功！')
                router.push({name: 'staff_list'})
            }catch(detail){
                ElMessage.error(detail)
            }
        }
    })
}

</script>

<template>
    <OAMain title="新增员工">
        <el-card shadow="always">
            <el-form :rules="rules" :model="staffForm" ref="formRef" label-width="80px">
                <el-form-item label="姓名" prop="realname">
                    <el-input v-model="staffForm.realname" placeholder="请输入姓名">
                    </el-input>
                </el-form-item>

                <el-form-item label="邮箱" prop="email">
                    <el-input v-model="staffForm.email" placeholder="请输入邮箱"> </el-input>
                </el-form-item>

                <el-form-item label="密码" prop="password">
                    <el-input v-model="staffForm.password" placeholder="请输入密码" type="password">
                    </el-input>
                </el-form-item>

                <el-form-item label="部门" prop="department_id">
                    <el-select v-if="isBoarder" v-model="staffForm.department_id" placeholder="请选择部门">
                        <el-option v-for="dept in departments" :key="dept.id" :label="dept.name" :value="dept.id"></el-option>
                    </el-select>
                    <el-input v-else readonly disabled placeholder="请输入部门" :value="authStore.user.department.name">
                    </el-input>
                </el-form-item>

                <el-form-item label="领导">
                    <el-input readonly disabled :placeholder="'[' + authStore.user.email + ']' + authStore.user.realname">
                    </el-input>
                </el-form-item>

                <el-form-item>
                    <el-button type="primary" @click="onSubmit"> 提交 </el-button>
                </el-form-item>
            </el-form>
        </el-card>
    </OAMain>
</template>

<style scoped></style>