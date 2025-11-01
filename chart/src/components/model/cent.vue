<template>
    <div class="map-container" :style="Style">
        <div class="demo-title">
            <h1>光伏板损坏位置定位</h1>
            <h3>无人机沿路航行图定位到光伏板损坏位置</h3>
        </div>
        <div id="map" ref="mapContainer"></div>
    </div>
</template>

<script setup>
import { onMounted, ref, defineProps, computed } from 'vue';

const mapContainer = ref(null);

var props = defineProps(['minwidth', 'height', 'maxwidth'])
const Style = computed(() => ({
    "width": '100%',
    flex: 1,
    "min-width": `${props.minwidth}px`,
    height: `${props.height}px`
}));

// 加载高德地图JS API
const loadAMapScript = () => {
    return new Promise((resolve) => {
        if (window.AMap) return resolve();
        const script = document.createElement('script');
        script.src = `https://webapi.amap.com/maps?v=2.0&key=a2617607724ca5055ae894d0ba132f63`;
        script.onload = resolve;
        document.head.appendChild(script);
    });
};

// 加载Loca库
const loadLocaScript = () => {
    return new Promise((resolve) => {
        if (window.Loca) return resolve();

        const script = document.createElement('script');
        script.src = `https://webapi.amap.com/loca?v=2.0&key=a2617607724ca5055ae894d0ba132f63`;
        script.onload = resolve;
        document.head.appendChild(script);
    });
};

onMounted(async () => {
    try {
        await loadAMapScript();
        await loadLocaScript();
        initMap();
    } catch (error) {
        console.error('地图加载失败:', error);
    }
});

function initMap() {
    // 使用深圳的正确坐标
    const map = new AMap.Map(mapContainer.value, {

        zoom: 11.5,
        center: [98.060344, 36.50995], // 深圳中心坐标
        pitch: 40,
        showLabel: false,
        viewMode: '3D',
    });

    const loca = new Loca.Container({ map, style: 'dark' });

    // 红色呼吸点
    const geoLevelF = new Loca.GeoJSONSource({
        data: {
            "type": "FeatureCollection",
            "features": [
                {
                    "type": "Feature",
                    "geometry": {
                        "type": "Point",
                        "coordinates": [98.060344, 36.50995]
                    },
                },
                {
                    "type": "Feature",
                    "geometry": {
                        "type": "Point",
                        "coordinates": [98.060344, 36.55995]
                    },
                },
                {
                    "type": "Feature",
                    "geometry": {
                        "type": "Point",
                        "coordinates": [98.069344, 36.60995]
                    },
                },
                {
                    "type": "Feature",
                    "geometry": {
                        "type": "Point",
                        "coordinates": [98.050344, 36.59995]
                    },
                },
                {
                    "type": "Feature",
                    "geometry": {
                        "type": "Point",
                        "coordinates": [98.010344, 36.55000]
                    },
                },
                {
                    "type": "Feature",
                    "geometry": {
                        "type": "Point",
                        "coordinates": [98.000344, 36.46000]
                    },
                },
                {
                    "type": "Feature",
                    "geometry": {
                        "type": "Point",
                        "coordinates": [98.000344, 36.46000]
                    },
                },
            ]
        }

    });

    const breathRed = new Loca.ScatterLayer({
        loca,
        zIndex: 113,
        opacity: 1,
        visible: true,
        zooms: [2, 22],
    });

    breathRed.setSource(geoLevelF);
    breathRed.setStyle({
        unit: 'meter',
        size: [2600, 2600],
        borderWidth: 0,
        texture: 'https://a.amap.com/Loca/static/loca-v2/demos/images/breath_red.png',
        duration: 500,
        animate: true,
    });

    loca.animate.start();
}
</script>

<style scoped>
.map-container {
    margin: 0;
    padding: 0;
}

#map {
    width: 100%;
    height: 100%;
}

.demo-title {
    position: fixed;
    z-index: 1;
    background: rgba(0, 0, 0, 0.5);
    padding: 10px;
    border-radius: 4px;
}

h1 {
    font-size: 18px;
    margin: 0;
    color: #fff;
}

h3 {
    font-size: 12px;
    font-weight: normal;
    margin-top: 5px;
    color: #ccc;
}
</style>