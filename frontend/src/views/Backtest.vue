<template>
  <div class="backtest">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>回测管理</span>
          <el-button type="primary" @click="showDialog = true">创建回测</el-button>
        </div>
      </template>

      <el-table :data="backtests" style="width: 100%">
        <el-table-column prop="id" label="ID" width="80" />
        <el-table-column prop="name" label="回测名称" />
        <el-table-column prop="symbol" label="交易标的" />
        <el-table-column prop="start_date" label="开始日期" />
        <el-table-column prop="end_date" label="结束日期" />
        <el-table-column prop="total_return" label="收益率">
          <template #default="scope">
            <span :style="{ color: scope.row.total_return > 0 ? 'green' : 'red' }">
              {{ scope.row.total_return ? scope.row.total_return.toFixed(2) + '%' : '-' }}
            </span>
          </template>
        </el-table-column>
        <el-table-column prop="status" label="状态">
          <template #default="scope">
            <el-tag :type="getStatusType(scope.row.status)">
              {{ getStatusText(scope.row.status) }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="150">
          <template #default="scope">
            <el-button size="small" @click="viewResult(scope.row)" :disabled="scope.row.status !== 'completed'">
              查看结果
            </el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <!-- 创建回测对话框 -->
    <el-dialog v-model="showDialog" title="创建回测" width="600px">
      <el-form :model="backtestForm" label-width="100px">
        <el-form-item label="策略">
          <el-select v-model="backtestForm.strategy_id" style="width: 100%">
            <el-option
              v-for="strategy in strategies"
              :key="strategy.id"
              :label="strategy.name"
              :value="strategy.id"
            />
          </el-select>
        </el-form-item>
        <el-form-item label="回测名称">
          <el-input v-model="backtestForm.name" />
        </el-form-item>
        <el-form-item label="交易标的">
          <el-input v-model="backtestForm.symbol" placeholder="如: BTC-USD" />
        </el-form-item>
        <el-form-item label="开始日期">
          <el-date-picker v-model="backtestForm.start_date" type="date" style="width: 100%" />
        </el-form-item>
        <el-form-item label="结束日期">
          <el-date-picker v-model="backtestForm.end_date" type="date" style="width: 100%" />
        </el-form-item>
        <el-form-item label="初始资金">
          <el-input-number v-model="backtestForm.initial_capital" :min="1000" :step="10000" style="width: 100%" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="showDialog = false">取消</el-button>
        <el-button type="primary" @click="createBacktest">创建</el-button>
      </template>
    </el-dialog>

    <!-- 回测结果对话框 -->
    <el-dialog v-model="showResultDialog" title="回测结果" width="800px">
      <div v-if="resultData">
        <el-descriptions :column="2" border>
          <el-descriptions-item label="初始资金">{{ resultData.initial_cash }}</el-descriptions-item>
          <el-descriptions-item label="最终价值">{{ resultData.final_value?.toFixed(2) }}</el-descriptions-item>
          <el-descriptions-item label="总收益率">
            <span :style="{ color: resultData.total_return > 0 ? 'green' : 'red' }">
              {{ resultData.total_return?.toFixed(2) }}%
            </span>
          </el-descriptions-item>
          <el-descriptions-item label="最大回撤">{{ resultData.max_drawdown?.toFixed(2) }}%</el-descriptions-item>
          <el-descriptions-item label="夏普比率">{{ resultData.sharpe_ratio?.toFixed(3) }}</el-descriptions-item>
          <el-descriptions-item label="胜率">{{ resultData.win_rate?.toFixed(2) }}%</el-descriptions-item>
          <el-descriptions-item label="总交易次数">{{ resultData.total_trades }}</el-descriptions-item>
          <el-descriptions-item label="盈利交易">{{ resultData.won_trades }}</el-descriptions-item>
        </el-descriptions>
      </div>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import api from '../api'

const backtests = ref([])
const strategies = ref([])
const showDialog = ref(false)
const showResultDialog = ref(false)
const resultData = ref(null)
const backtestForm = ref({
  strategy_id: null,
  name: '',
  symbol: 'BTC-USD',
  start_date: null,
  end_date: null,
  initial_capital: 100000
})

const loadBacktests = async () => {
  try {
    backtests.value = await api.get('/backtest')
  } catch (error) {
    ElMessage.error('加载回测列表失败: ' + error.message)
  }
}

const loadStrategies = async () => {
  try {
    strategies.value = await api.get('/strategies')
    if (strategies.value.length > 0) {
      backtestForm.value.strategy_id = strategies.value[0].id
    }
  } catch (error) {
    ElMessage.error('加载策略列表失败: ' + error.message)
  }
}

const createBacktest = async () => {
  try {
    await api.post('/backtest', {
      ...backtestForm.value,
      start_date: backtestForm.value.start_date.toISOString(),
      end_date: backtestForm.value.end_date.toISOString()
    })
    ElMessage.success('回测任务已创建，正在后台运行...')
    showDialog.value = false
    loadBacktests()
  } catch (error) {
    ElMessage.error('创建回测失败: ' + error.message)
  }
}

const viewResult = async (backtest) => {
  try {
    resultData.value = await api.get(`/backtest/${backtest.id}/result`)
    showResultDialog.value = true
  } catch (error) {
    ElMessage.error('获取回测结果失败: ' + error.message)
  }
}

const getStatusType = (status) => {
  const map = {
    'pending': 'info',
    'running': 'warning',
    'completed': 'success',
    'failed': 'danger'
  }
  return map[status] || 'info'
}

const getStatusText = (status) => {
  const map = {
    'pending': '等待中',
    'running': '运行中',
    'completed': '已完成',
    'failed': '失败'
  }
  return map[status] || status
}

onMounted(() => {
  loadBacktests()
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

