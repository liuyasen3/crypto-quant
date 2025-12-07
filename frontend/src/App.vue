<template>
  <el-container class="app-container">
    <el-header class="app-header">
      <div class="header-content">
        <h1>量化交易系统</h1>
        <el-menu
          :default-active="activeIndex"
          class="header-menu"
          mode="horizontal"
          router
        >
          <el-menu-item index="/dashboard">仪表盘</el-menu-item>
          <el-menu-item index="/strategies">策略管理</el-menu-item>
          <el-menu-item index="/backtest">回测</el-menu-item>
          <el-menu-item index="/trading">交易</el-menu-item>
          <el-menu-item index="/accounts">账户管理</el-menu-item>
        </el-menu>
      </div>
    </el-header>
    <el-main class="app-main">
      <router-view />
    </el-main>
  </el-container>
</template>

<script setup>
import { ref, computed } from 'vue'
import { useRoute } from 'vue-router'

const route = useRoute()
const activeIndex = computed(() => route.path)
</script>

<style>
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

body {
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
}

.app-container {
  height: 100vh;
}

.app-header {
  background-color: #409eff;
  color: white;
  padding: 0;
  height: 60px !important;
  line-height: 60px;
}

.header-content {
  display: flex;
  align-items: center;
  justify-content: space-between;
  height: 100%;
  padding: 0 20px;
}

.header-content h1 {
  font-size: 20px;
  margin: 0;
  margin-right: 40px;
}

.header-menu {
  background-color: transparent;
  border-bottom: none;
}

.header-menu .el-menu-item {
  color: rgba(255, 255, 255, 0.8);
  border-bottom: 2px solid transparent;
}

.header-menu .el-menu-item:hover,
.header-menu .el-menu-item.is-active {
  color: white;
  border-bottom-color: white;
  background-color: rgba(255, 255, 255, 0.1);
}

.app-main {
  padding: 20px;
  background-color: #f5f5f5;
  overflow-y: auto;
}
</style>

