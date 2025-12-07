<template>
  <div class="dashboard">
    <el-row :gutter="20">
      <el-col :span="6">
        <el-card>
          <div class="stat-item">
            <div class="stat-label">总账户数</div>
            <div class="stat-value">{{ stats.totalAccounts }}</div>
          </div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card>
          <div class="stat-item">
            <div class="stat-label">活跃策略</div>
            <div class="stat-value">{{ stats.activeStrategies }}</div>
          </div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card>
          <div class="stat-item">
            <div class="stat-label">总回测数</div>
            <div class="stat-value">{{ stats.totalBacktests }}</div>
          </div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card>
          <div class="stat-item">
            <div class="stat-label">今日交易</div>
            <div class="stat-value">{{ stats.todayTrades }}</div>
          </div>
        </el-card>
      </el-col>
    </el-row>

    <el-row :gutter="20" style="margin-top: 20px">
      <el-col :span="24">
        <el-card>
          <template #header>
            <span>系统状态</span>
          </template>
          <el-descriptions :column="3" border>
            <el-descriptions-item label="API状态">
              <el-tag :type="apiStatus === 'healthy' ? 'success' : 'danger'">
                {{ apiStatus === 'healthy' ? '正常' : '异常' }}
              </el-tag>
            </el-descriptions-item>
            <el-descriptions-item label="数据库">正常</el-descriptions-item>
            <el-descriptions-item label="版本">v1.0.0</el-descriptions-item>
          </el-descriptions>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import api from '../api'

const stats = ref({
  totalAccounts: 0,
  activeStrategies: 0,
  totalBacktests: 0,
  todayTrades: 0
})

const apiStatus = ref('checking')

const loadStats = async () => {
  try {
    // 获取账户数
    const accounts = await api.get('/accounts')
    stats.value.totalAccounts = accounts.length || 0

    // 获取策略数
    const strategies = await api.get('/strategies')
    stats.value.activeStrategies = strategies.filter(s => s.is_active).length || 0

    // 获取回测数
    const backtests = await api.get('/backtest')
    stats.value.totalBacktests = backtests.length || 0

    // 检查API状态
    const health = await api.get('/health')
    apiStatus.value = health.status === 'healthy' ? 'healthy' : 'error'
  } catch (error) {
    console.error('加载统计数据失败:', error)
    apiStatus.value = 'error'
  }
}

onMounted(() => {
  loadStats()
})
</script>

<style scoped>
.dashboard {
  padding: 20px;
}

.stat-item {
  text-align: center;
}

.stat-label {
  font-size: 14px;
  color: #666;
  margin-bottom: 10px;
}

.stat-value {
  font-size: 32px;
  font-weight: bold;
  color: #409eff;
}
</style>

