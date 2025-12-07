<template>
  <div class="strategies">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>策略管理</span>
          <el-button type="primary" @click="showDialog = true">创建策略</el-button>
        </div>
      </template>

      <el-table :data="strategies" style="width: 100%">
        <el-table-column prop="id" label="ID" width="80" />
        <el-table-column prop="name" label="策略名称" />
        <el-table-column prop="strategy_type" label="策略类型" />
        <el-table-column prop="description" label="描述" />
        <el-table-column prop="is_active" label="状态">
          <template #default="scope">
            <el-tag :type="scope.row.is_active ? 'success' : 'info'">
              {{ scope.row.is_active ? '激活' : '未激活' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="200">
          <template #default="scope">
            <el-button size="small" @click="editStrategy(scope.row)">编辑</el-button>
            <el-button size="small" type="danger" @click="deleteStrategy(scope.row.id)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <!-- 创建/编辑策略对话框 -->
    <el-dialog v-model="showDialog" :title="editingStrategy ? '编辑策略' : '创建策略'" width="600px">
      <el-form :model="strategyForm" label-width="100px">
        <el-form-item label="策略名称">
          <el-input v-model="strategyForm.name" />
        </el-form-item>
        <el-form-item label="策略类型">
          <el-select v-model="strategyForm.strategy_type" style="width: 100%">
            <el-option label="MA均线策略" value="ma" />
          </el-select>
        </el-form-item>
        <el-form-item label="描述">
          <el-input v-model="strategyForm.description" type="textarea" :rows="3" />
        </el-form-item>
        <el-form-item label="参数">
          <el-input v-model="strategyForm.params" placeholder='JSON格式，如: {"ma_period_short": 10, "ma_period_long": 30}' />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="showDialog = false">取消</el-button>
        <el-button type="primary" @click="saveStrategy">保存</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import api from '../api'

const strategies = ref([])
const showDialog = ref(false)
const editingStrategy = ref(null)
const strategyForm = ref({
  name: '',
  strategy_type: 'ma',
  description: '',
  params: '{"ma_period_short": 10, "ma_period_long": 30}'
})

const loadStrategies = async () => {
  try {
    strategies.value = await api.get('/strategies')
  } catch (error) {
    ElMessage.error('加载策略列表失败: ' + error.message)
  }
}

const saveStrategy = async () => {
  try {
    if (editingStrategy.value) {
      await api.put(`/strategies/${editingStrategy.value.id}`, strategyForm.value)
      ElMessage.success('策略更新成功')
    } else {
      await api.post('/strategies', strategyForm.value)
      ElMessage.success('策略创建成功')
    }
    showDialog.value = false
    editingStrategy.value = null
    resetForm()
    loadStrategies()
  } catch (error) {
    ElMessage.error('保存失败: ' + error.message)
  }
}

const editStrategy = (strategy) => {
  editingStrategy.value = strategy
  strategyForm.value = {
    name: strategy.name,
    strategy_type: strategy.strategy_type,
    description: strategy.description || '',
    params: strategy.params || '{}'
  }
  showDialog.value = true
}

const deleteStrategy = async (id) => {
  try {
    await ElMessageBox.confirm('确定要删除这个策略吗？', '提示', {
      type: 'warning'
    })
    await api.delete(`/strategies/${id}`)
    ElMessage.success('删除成功')
    loadStrategies()
  } catch (error) {
    if (error !== 'cancel') {
      ElMessage.error('删除失败: ' + error.message)
    }
  }
}

const resetForm = () => {
  strategyForm.value = {
    name: '',
    strategy_type: 'ma',
    description: '',
    params: '{"ma_period_short": 10, "ma_period_long": 30}'
  }
}

onMounted(() => {
  loadStrategies()
})
</script>

<style scoped>
.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
</style>

