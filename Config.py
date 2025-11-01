#coding:utf-8

# 图片及视频检测结果保存路径
save_path = 'save_data'

# 使用的模型路径
model_path = 'models/best.pt'

names = {0: 'rolled-in_scale', 1:'patches',2: 'crazing',
         3:'pitted_surface',4: 'inclusion', 5:'scratches',}
CH_names = ['氧化皮', '斑块','裂缝',
            '点蚀表面','夹杂物','划痕']
