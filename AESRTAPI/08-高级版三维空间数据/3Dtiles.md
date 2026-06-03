# 3Dtiles

## 创建3Dtiles图层

```javascript
const entityObj = new App.TilesLayer({
  "url": "file:///D:/IBG/3DTiles/3DTiles/HNWN/3dt_Aes/tileset.json",
  "heads": {}, //[可选]
  "bActive": true, //color是否生效
  "color": "ff23c9ff",
});

// tip::: 向场景中添加实体
const res = await App.Scene.Add(entityObj);
console.log(res);

// tip::: 缓存全局对象,用于后续操作
cache.set('tiles', entityObj);
```

## 显示/隐藏图层

```javascript
const object = cache.get('tiles');

const res = await object.SetLayerVisible(false);

//true: 显示; false: 隐藏
```

## 聚焦到图层

```javascript
const json = {
  "rotation": {
    "pitch": -60, //俯仰角;取值范围[-90~0]
    "yaw": 0, //偏航角;取值范围[-180~180](0:东; 90:南; -90:北)
    "roll": 0 //翻滚角;取值范围[-180~180]
  },
  "distanceFactor": 0.2, //视野参数范围[0.1~1]; 占满屏幕百分比
  "flyTime": 1 //过渡时长(单位:秒)
};

// tip::: 获取创建时缓存的对象
const object = cache.get('tiles');

const res = await object.SetLayerFocus(json);
```

## 设置图层偏移

```javascript
const json = [8000, 8000, 5000] //X,Y,Z轴偏移量(单位: cm)

// 获取创建时缓存的对象
const object = cache.get('tiles');

const res = await object.SetLayerOffset(json);
```

## 设置图层旋转

```javascript
const json = {
  "rotation": {
    "pitch": 0, //俯仰角;取值范围[-180~180]
    "yaw": 30, //偏航角;取值范围[-180~180]
    "roll": 0 //翻滚角;取值范围[-180~180]
  }
};

// 获取创建时缓存的对象
const object = cache.get('tiles');

const res = await object.SetLayerRotation(json);
```

## 获取图层信息

```javascript
// tip::: 获取创建时缓存的对象
const object = cache.get('tiles');

const res = await object.GetLayerInfo();
```

## 删除图层

```javascript
// tip::: 获取创建时缓存的对象
const object = cache.get('tiles');

const res = await object.Delete();
```
