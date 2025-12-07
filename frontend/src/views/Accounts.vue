<template>
  <div class="accounts">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>账户管理</span>
          <el-button type="primary" @click="showDialog = true">创建账户</el-button>
        </div>
      </template>

      <el-table :data="accounts" style="width: 100%">
        <el-table-column prop="id" label="ID" width="80" />
        <el-table-column prop="name" label="账户名称" />
        <el-table-column prop="exchange" label="交易所" />
        <el-table-column prop="balance" label="余额">
          <template #default="scope">
            {{ scope.row.balance?.toFixed(2) || '0.00' }}
          </template>
        </el-table-column>
        <el-table-column prop="is_active" label="状态">
          <template #default="scope">
            <el-tag :type="scope.row.is_active ? 'success' : 'info'">
              {{ scope.row.is_active ? '激活' : '未激活' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="200">
          <template #default="scope">
            <el-button size="small" @click="editAccount(scope.row)">编辑</el-button>
            <el-button size="small" type="danger" @click="deleteAccount(scope.row.id)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <!-- 创建/编辑账户对话框 -->
    <el-dialog v-model="showDialog" :title="editingAccount ? '编辑账户' : '创建账户'" width="600px">
      <el-form :model="accountForm" label-width="100px">
        <el-form-item label="账户名称">
          <el-input v-model="accountForm.name" />
        </el-form-item>
        <el-form-item label="交易所">
          <el-select v-model="accountForm.exchange" style="width: 100%">
            <el-option label="币安" value="binance" />
          </el-select>
        </el-form-item>
        <el-form-item label="API Key">
          <el-input v-model="accountForm.api_key" type="password" show-password />
        </el-form-item>
        <el-form-item label="API Secret">
          <el-input v-model="accountForm.api_secret" type="password" show-password />
        </el-form-item>
        <el-form-item label="状态">
          <el-switch v-model="accountForm.is_active" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="showDialog = false">取消</el-button>
        <el-button type="primary" @click="saveAccount">保存</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import api from '../api'

const accounts = ref([])
const showDialog = ref(false)
const editingAccount = ref(null)
const accountForm = ref({
  name: '',
  exchange: 'binance',
  api_key: '',
  api_secret: '',
  is_active: true
})

const loadAccounts = async () => {
  try {
    accounts.value = await api.get('/accounts')
  } catch (error) {
    ElMessage.error('加载账户列表失败: ' + error.message)
  }
}

const saveAccount = async () => {
  try {
    if (editingAccount.value) {
      await api.put(`/accounts/${editingAccount.value.id}`, accountForm.value)
      ElMessage.success('账户更新成功')
    } else {
      await api.post('/accounts', accountForm.value)
      ElMessage.success('账户创建成功')
    }
    showDialog.value = false
    editingAccount.value = null
    resetForm()
    loadAccounts()
  } catch (error) {
    ElMessage.error('保存失败: ' + error.message)
  }
}

const editAccount = (account) => {
  editingAccount.value = account
  accountForm.value = {
    name: account.name,
    exchange: account.exchange,
    api_key: account.api_key || '',
    api_secret: account.api_secret || '',
    is_active: account.is_active
  }
  showDialog.value = true
}

const deleteAccount = async (id) => {
  try {
    await ElMessageBox.confirm('确定要删除这个账户吗？', '提示', {
      type: 'warning'
    })
    await api.delete(`/accounts/${id}`)
    ElMessage.success('删除成功')
    loadAccounts()
  } catch (error) {
    if (error !== 'cancel') {
      ElMessage.error('删除失败: ' + error.message)
    }
  }
}

const resetForm = () => {
  accountForm.value = {
    name: '',
    exchange: 'binance',
    api_key: '',
    api_secret: '',
    is_active: true
  }
}

onMounted(() => {
  loadAccounts()
})
</script>

<style scoped>
.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
</style>

