# GIS事件监听

## GIS场景事件

```javascript
App.Renderer.RegisterSceneEvent([
    {
       name: 'OnCreateGeoLayerEvent', func: async function (res) {
           // 用于GisApi； WMS,WMTS 添加 报错回调
        }
     },
    {
       name: 'OnGeoLayerFeatureClicked', func: async function (res) {
           // 用于GisApi；点击实体回调
        }
     }
])
```

```
<p><span style="color: rgb(230, 0, 0);">注：OnGeoLayerFeatureClicked 事件回调，新增featureType字段，用于区分点/线/面 (GIS API Version &gt;= 2.1.0)</span></p>
```
