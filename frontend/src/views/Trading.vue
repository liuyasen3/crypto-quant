<template>
  <div class="trading">
    <el-row :gutter="20">
      <el-col :span="12">
        <el-card>
          <template #header>
            <span>下单</span>
          </template>
          <el-form :model="orderForm" label-width="100px">
            <el-form-item label="账户">
              <el-select v-model="orderForm.account_id" style="width: 100%">
                <el-option
                  v-for="account in accounts"
                  :key="account.id"
                  :label="account.name"
                  :value="account.id"
                />
              </el-select>
            </el-form-item>
            <el-form-item label="交易对">
              <el-input v-model="orderForm.symbol" placeholder="如: BTC-USD" />
            </el-form-item>
            <el-form-item label="方向">
              <el-radio-group v-model="orderForm.side">
                <el-radio label="buy">买入</el-radio>
                <el-radio label="sell">卖出</el-radio>
              </el-radio-group>
            </el-form-item>
            <el-form-item label="订单类型">
              <el-select v-model="orderForm.order_type" style="width: 100%">
                <el-option label="市价单" value="market" />
                <el-option label="限价单" value="limit" />
              </el-select>
            </el-form-item>
            <el-form-item label="数量">
              <el-input-number v-model="orderForm.quantity" :min="0.001" :step="0.1" style="width: 100%" />
            </el-form-item>
            <el-form-item label="价格" v-if="orderForm.order_type === 'limit'">
              <el-input-number v-model="orderForm.price" :min="0" :step="0.01" style="width: 100%" />
            </el-form-item>
            <el-form-item>
              <el-button type="primary" @click="placeOrder">下单</el-button>
            </el-form-item>
          </el-form>
        </el-card>
      </el-col>
      <el-col :span="12">
        <el-card>
          <template #header>
            <span>账户余额</span>
            <el-button style="float: right" size="small" @click="refreshBalance">刷新</el-button>
          </template>
          <div v-if="selectedAccount">
            <el-descriptions :column="1" border>
              <el-descriptions-item label="账户名称">{{ selectedAccount.name }}</el-descriptions-item>
              <el-descriptions-item label="余额">
                {{ accountBalance.balance?.toFixed(2) || '0.00' }} USDT
              </el-descriptions-item>
            </el-descriptions>
          </div>
          <el-empty v-else description="请选择账户" />
        </el-card>
      </el-col>
    </el-row>

    <el-card style="margin-top: 20px">
      <template #header>
        <span>订单列表</span>
      </template>
      <el-table :data="orders" style="width: 100%">
        <el-table-column prop="id" label="ID" width="80" />
        <el-table-column prop="symbol" label="交易对" />
        <el-table-column prop="side" label="方向">
          <template #default="scope">
            <el-tag :type="scope.row.side === 'buy' ? 'success' : 'danger'">
              {{ scope.row.side === 'buy' ? '买入' : '卖出' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="quantity" label="数量" />
        <el-table-column prop="price" label="价格" />
        <el-table-column prop="status" label="状态">
          <template #default="scope">
            <el-tag :type="getOrderStatusType(scope.row.status)">
              {{ getOrderStatusText(scope.row.status) }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="created_at" label="创建时间" />
      </el-table>
    </el-card>
  </div>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue'
import { ElMessage } from 'element-plus'
import api from '../api'

const accounts = ref([])
const orders = ref([])
const accountBalance = ref({})
const selectedAccount = ref(null)
const orderForm = ref({
  account_id: null,
  symbol: 'BTC-USD',
  side: 'buy',
  order_type: 'market',
  quantity: 0.001,
  price: null
})

const loadAccounts = async () => {
  try {
    accounts.value = await api.get('/accounts')
    if (accounts.value.length > 0) {
      orderForm.value.account_id = accounts.value[0].id
      selectedAccount.value = accounts.value[0]
      refreshBalance()
    }
  } catch (error) {
    ElMessage.error('加载账户列表失败: ' + error.message)
  }
}

const loadOrders = async () => {
  try {
    if (orderForm.value.account_id) {
      orders.value = await api.get('/trading/orders', {
        params: { account_id: orderForm.value.account_id }
      })
    }
  } catch (error) {
    ElMessage.error('加载订单列表失败: ' + error.message)
  }
}

const refreshBalance = async () => {
  if (!orderForm.value.account_id) return
  try {
    accountBalance.value = await api.get(`/trading/accounts/${orderForm.value.account_id}/balance`)
  } catch (error) {
    ElMessage.error('获取余额失败: ' + error.message)
  }
}

const placeOrder = async () => {
  try {
    await api.post('/trading/orders', orderForm.value)
    ElMessage.success('订单已提交')
    loadOrders()
    refreshBalance()
  } catch (error) {
    ElMessage.error('下单失败: ' + error.message)
  }
}

const getOrderStatusType = (status) => {
  const map = {
    'pending': 'warning',
    'filled': 'success',
    'cancelled': 'info',
    'failed': 'danger'
  }
  return map[status] || 'info'
}

const getOrderStatusText = (status) => {
  const map = {
    'pending': '待成交',
    'filled': '已成交',
    'cancelled': '已取消',
    'failed': '失败'
  }
  return map[status] || status
}

watch(() => orderForm.value.account_id, (newId) => {
  selectedAccount.value = accounts.value.find(a => a.id === newId)
  if (selectedAccount.value) {
    refreshBalance()
    loadOrders()
  }
})

onMounted(() => {
  loadAccounts()
  loadOrders()
})
</script>

<style scoped>
.trading {
  padding: 20px;
}
</style>

