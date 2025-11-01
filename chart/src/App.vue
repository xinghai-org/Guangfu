<template>
  <div class="container">
     <cent class="map-item" :minwidth="400" :height="665" :maxwidth="45"/>
     <div class="con">
      <chart class="chart-item" :width="400" :height="330"/>
      <cate class="chart-item" :width="400" :height="330"/>
      <bart class="chart-item" :width="400" :height="330"/>
      <piet class="chart-item" :width="400" :height="330"/>
    </div>

  </div>
</template>

<script setup>
import chart from './components/model/char.vue'
import cent from './components/model/cent.vue'
import cate from './components/model/cate.vue'
import bart from './components/model/bart.vue'
import piet from './components/model/piet.vue'
</script>

<style scoped>
.container {
  flex-wrap: wrap;
  display: flex;
  min-height: 100vh;
  gap: 16px;
  padding: 16px;
  background: #ffffff;
}
.con{
  padding:0;
  margin:0;
  width:1060px;
  display: flex;
  flex-wrap: wrap;
  align-content: flex-start;   /* 关键！让行紧密排列，不拉伸 */
  gap: 10px; /* 可选，控制项目间距 */
}
.sidebar {
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.main-content {
  flex: 1;
  min-width: 600px;
  display: flex;
}

.chart-item {
  border-radius: 8px;
  padding: 12px;
  box-shadow: 0 2px 8px rgba(0,0,0,0.1);
}

.map-item {
  flex: 1;
  border-radius: 8px;
  overflow: hidden;
  box-shadow: 0 2px 8px rgba(0,0,0,0.2);
}
</style>