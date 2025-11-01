<template>
    <div class="styles" ref="model"></div>
</template>

<script setup>
import * as echarts from 'echarts';
import { ref, onMounted } from 'vue';

var model = ref(null)
var option;
var myChart
onMounted(() => {
    myChart = echarts.init(model.value);
    myChart.setOption(option.value);
})



option = ref({
    title:{
        text:'光伏板缺陷类别比重',
        left:'center'
    },
    tooltip: {
        trigger: 'item'
    },
    legend: {
        top: '7%',
        left: 'center'
    },
    series: [
        {
            name: 'Access From',
            type: 'pie',
            radius: ['40%', '70%'],
            avoidLabelOverlap: false,
            itemStyle: {
                borderRadius: 10,
                borderColor: '#fff',
                borderWidth: 2
            },
            label: {
                show: false,
                position: 'center'
            },
            emphasis: {
                label: {
                    show: true,
                    fontSize: 20,
                    fontWeight: 'bold'
                }
            },

            data: [
                { value: 1048, name: '氧化皮' },
                { value: 735, name: '斑块' },
                { value: 580, name: '裂缝' },
                { value: 484, name: '划痕' },
                { value: 300, name: '夹杂物' }
            ]
        }
    ]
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