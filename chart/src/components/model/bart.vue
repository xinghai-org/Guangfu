<template>
    <div class="styles" ref="model"></div>
</template>

<script setup>
import * as echarts from 'echarts';
import { ref, onMounted } from 'vue';
var model = ref(null)
var app = {};

var myChart
var option;

onMounted(() => {
    myChart = echarts.init(model.value);
    myChart.setOption(option.value);
});

option = ref({
    title:{text:''},
    legend: {top:32},
    tooltip: {},
    dataset: {
        dimensions: ['product', '三月', '四月', '五月'],
        source: [
            { product: '划痕', 三月: 43.3, 四月: 85.8, 五月: 93.7 },
            { product: '点腐表', 三月: 83.1, 四月: 73.4, 五月: 55.1 },
            { product: '裂缝', 三月: 86.4, 四月: 65.2, 五月: 82.5 },
            { product: '氧化皮', 三月: 72.4, 四月: 53.9, 五月: 39.1 }
        ]
    },
    xAxis: { type: 'category' },
    yAxis: {},
    series: [{ type: 'bar' }, { type: 'bar' }, { type: 'bar' }]
})

</script>

<style scoped>
.styles {
    width: 500px;
    height: 300px;
    padding: 0;
    margin: 0;
}
</style>