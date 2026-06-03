# BIM事件监听

## BIM场景事件

```javascript
App.Renderer.RegisterSceneEvent([
  {
    name: 'OnMouseEnterComponent',
    func: async (res) => {
      // 鼠标滑入构件事件回调（需先激活目标层级BIM模型）; 包含鼠标所在叶子级构件及其所属的所有上级构件的nodeId，level及其他数据信息
      console.log(res);
    }
  },
 {
    name: 'OnMouseOutComponent',
    func: async (res) => {
      // 鼠标滑出构件事件回调（需先激活目标层级BIM模型）; 包含鼠标所在叶子级构件及其所属的所有上级构件的nodeId，level及其他数据信息
      console.log(res);
    }
  },
{
    name: 'OnNodeClicked',
    func: async (res) => {
      // 层级模型构件被点击事件回调（需先激活目标层级BIM模型）; 包含鼠标所在叶子级构件及其所属的所有上级构件的nodeId，level及其他数据信息
      console.log(res);
    }
  }
])
```
