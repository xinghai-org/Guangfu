<template>
    <div class="chart-container" ref="chart"></div>
</template>

<script setup>
import * as echarts from 'echarts';
import { ref, onMounted } from 'vue';

const chart = ref(null); // DOM 引用
const option = ref({
    title:{
        text:'光伏板缺陷统计（月）',
        left:'center',
        top:20
    },
    xAxis: {
        type: 'category',
        data: Array.from({ length: 30 }, (_, i) => i + 1)
    },
    yAxis: { type: 'value' },
    series: [{
        data: [150, 230, 224, 218, 135, 147, 260,200,180,230,210,230,241,268,123,149,210,140,183,167,210,212,198,160,130,119,0,180,210],
        type: 'line'
    }]
});

let myChart; // 存储 ECharts 实例

onMounted(() => {
    myChart = echarts.init(chart.value);
    myChart.setOption(option.value);
});
</script>

<style scoped>
.chart-container {
    margin: 0;
    padding: 0;
    width: 500px;
    height: 300px;
}
</style>