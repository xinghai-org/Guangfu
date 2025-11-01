<template>
    <div ref="chartDom" class="abc"></div>
</template>

<style>
.abc {
    margin: 0;
    padding: 0;
    width: 500px;
    height: 300px;
}
</style>

<script setup>
import { ref, onMounted, defineProps } from 'vue';
import * as echarts from 'echarts';
const props = defineProps(['width', 'height'])


const chartDom = ref(null);
let myChart;
let option;

const layouts = [
    [[0, 0]],
    [
        [-0.25, 0],
        [0.25, 0]
    ],
    [
        [0, -0.2],
        [-0.2, 0.2],
        [0.2, 0.2]
    ],
    [
        [-0.25, -0.25],
        [-0.25, 0.25],
        [0.25, -0.25],
        [0.25, 0.25]
    ]
];
const pathes = [
    'M617.92 516.096l272 272-101.824 101.824-272-272-272 272-101.856-101.824 272-272-275.008-275.04L241.056 139.2l275.04 275.04 275.04-275.04 101.824 101.824-275.04 275.04z'
];
const colors = ['#c4332b', '#16B644', '#6862FD', '#FDC763'];

function getVirtulData(year) {
    year = year || '2017';
    let date = +echarts.number.parseDate(year + '-01-01');
    let end = +echarts.number.parseDate(+year + 1 + '-01-01');
    let dayTime = 3600 * 24 * 1000;
    let data = [
        ['2017-03-01', '0'],
        ['2017-03-03', '0'],
        ['2017-03-10', '0'],
        ['2017-03-11', '0'],
        ['2017-03-12', '0'],
        ['2017-03-15', '0'],
        ['2017-03-27', '0'],
        ['2017-03-28', '0'],
        ['2017-03-29', '0']
    ];
    for (let time = date; time < end; time += dayTime) {
        let items = [];
        let eventCount = Math.round(Math.random() * pathes.length);
        data.push([echarts.time.format(time, '{yyyy}-{MM}-{dd}'), items.join('|')]);
    }
    return data;
}

onMounted(() => {
    myChart = echarts.init(chartDom.value);

    option = {
        title: {
            text: '光伏板检测损坏情况',
            left: 'center'
        },
        tooltip: {
        },
        calendar: [
            {
                left: 'center',
                bottom: 0,
                cellSize: [55, 50],
                yearLabel: { show: false },
                orient: 'vertical',
                dayLabel: {
                    firstDay: 1,
                    nameMap: 'cn',
                    margin: 8,
                },
                monthLabel: {
                    show: false,
                    
                    
                },
                range: '2017-03'
            }
        ],
        series: [
            {
                type: 'custom',
                coordinateSystem: 'calendar',
                renderItem: function (params, api) {
                    const cellPoint = api.coord(api.value(0));
                    const cellWidth = params.coordSys.cellWidth;
                    const cellHeight = params.coordSys.cellHeight;
                    const value = api.value(1);
                    const events = value && value.split('|');
                    if (isNaN(cellPoint[0]) || isNaN(cellPoint[1])) {
                        return;
                    }
                    const group = {
                        type: 'group',
                        children:
                            (layouts[events.length - 1] || []).map(function (
                                itemLayout,
                                index
                            ) {
                                return {
                                    type: 'path',
                                    shape: {
                                        pathData: pathes[+events[index]],
                                        x: -8,
                                        y: -8,
                                        width: 16,
                                        height: 16
                                    },
                                    position: [
                                        cellPoint[0] +
                                        echarts.number.linearMap(
                                            itemLayout[0],
                                            [-0.5, 0.5],
                                            [-cellWidth / 2, cellWidth / 2]
                                        ),
                                        cellPoint[1] +
                                        echarts.number.linearMap(
                                            itemLayout[1],
                                            [-0.5, 0.5],
                                            [-cellHeight / 2 + 20, cellHeight / 2]
                                        )
                                    ],
                                    style: {
                                        fill: colors[+events[index]]
                                    }
                                };
                            }) || []
                    };
                    group.children.push({
                        type: 'text',
                        style: {
                            x: cellPoint[0],
                            y: cellPoint[1] - cellHeight / 2 + 15,
                            text: echarts.time.format(api.value(0), '{dd}'),
                            fill: '#777',
                            textFont: api.font({ fontSize: 14 })
                        }
                    });
                    return group;
                },
                dimensions: [undefined, { type: 'ordinal' }],
                data: getVirtulData('2017')
            }
        ]
    };

    option && myChart.setOption(option);
});
</script>