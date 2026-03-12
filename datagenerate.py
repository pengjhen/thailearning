import pandas as pd

# 完整的 44 個泰文子音資料
thai_consonants_data = [
    # 中子音 (Mid Class) - 共 9 個
    {"char": "ก", "name": "Ko Kai", "meaning": "雞", "class": "Mid", "phonetic": "k"},
    {"char": "จ", "name": "Cho Chan", "meaning": "盤子", "class": "Mid", "phonetic": "ch"},
    {"char": "ฎ", "name": "Do Cha-da", "meaning": "尖頂冠", "class": "Mid", "phonetic": "d"},
    {"char": "ฏ", "name": "To Pa-tak", "meaning": "刺棒", "class": "Mid", "phonetic": "t"},
    {"char": "ด", "name": "Do Dek", "meaning": "小孩", "class": "Mid", "phonetic": "d"},
    {"char": "ต", "name": "To Tao", "meaning": "烏龜", "class": "Mid", "phonetic": "t"},
    {"char": "บ", "name": "Bo Bai-mai", "meaning": "葉子", "class": "Mid", "phonetic": "b"},
    {"char": "ป", "name": "Po Pla", "meaning": "魚", "class": "Mid", "phonetic": "p"},
    {"char": "อ", "name": "O Ang", "meaning": "盆子", "class": "Mid", "phonetic": "o"},

    # 高子音 (High Class) - 共 11 個
    {"char": "ข", "name": "Kho Khai", "meaning": "蛋", "class": "High", "phonetic": "kh"},
    {"char": "ฃ", "name": "Kho Khuat", "meaning": "瓶子", "class": "High", "phonetic": "kh"},
    {"char": "ฉ", "name": "Cho Ching", "meaning": "鈸", "class": "High", "phonetic": "ch"},
    {"char": "ฐ", "name": "Tho Than", "meaning": "底座", "class": "High", "phonetic": "th"},
    {"char": "ถ", "name": "Tho Thung", "meaning": "袋子", "class": "High", "phonetic": "th"},
    {"char": "ผ", "name": "Pho Phueng", "meaning": "蜜蜂", "class": "High", "phonetic": "ph"},
    {"char": "ฝ", "name": "Fo Fa", "meaning": "蓋子", "class": "High", "phonetic": "f"},
    {"char": "ศ", "name": "So Sala", "meaning": "涼亭", "class": "High", "phonetic": "s"},
    {"char": "ษ", "name": "So Rue-si", "meaning": "隱士", "class": "High", "phonetic": "s"},
    {"char": "ส", "name": "So Suea", "meaning": "老虎", "class": "High", "phonetic": "s"},
    {"char": "ห", "name": "Ho Hip", "meaning": "箱子", "class": "High", "phonetic": "h"},

    # 低子音 (Low Class) - 共 24 個
    {"char": "ค", "name": "Kho Khwai", "meaning": "水牛", "class": "Low", "phonetic": "kh"},
    {"char": "ฅ", "name": "Kho Khon", "meaning": "人", "class": "Low", "phonetic": "kh"},
    {"char": "ฆ", "name": "Kho Ra-khang", "meaning": "大鐘", "class": "Low", "phonetic": "kh"},
    {"char": "ง", "name": "Ngo ngu", "meaning": "蛇", "class": "Low", "phonetic": "ng"},
    {"char": "ช", "name": "Cho Choer", "meaning": "大象", "class": "Low", "phonetic": "ch"},
    {"char": "ซ", "name": "So So", "meaning": "鎖鏈", "class": "Low", "phonetic": "s"},
    {"char": "ฌ", "name": "Cho Koe", "meaning": "樹木", "class": "Low", "phonetic": "ch"},
    {"char": "ญ", "name": "Yo Ying", "meaning": "女性", "class": "Low", "phonetic": "y"},
    {"char": "ฎ", "name": "Do Cha-da", "meaning": "尖頂冠", "class": "Low", "phonetic": "d"},
    {"char": "ฑ", "name": "Tho Mon-tho", "meaning": "曼陀女", "class": "Low", "phonetic": "th"},
    {"char": "ฒ", "name": "Tho Phu-thao", "meaning": "老人", "class": "Low", "phonetic": "th"},
    {"char": "ณ", "name": "No Nen", "meaning": "小沙彌", "class": "Low", "phonetic": "n"},
    {"char": "ท", "name": "Tho Tha-han", "meaning": "士兵", "class": "Low", "phonetic": "th"},
    {"char": "ธ", "name": "Tho Tho-ng", "meaning": "旗幟", "class": "Low", "phonetic": "th"},
    {"char": "น", "name": "No Nu", "meaning": "老鼠", "class": "Low", "phonetic": "n"},
    {"char": "พ", "name": "Pho Phan", "meaning": "托盤", "class": "Low", "phonetic": "ph"},
    {"char": "ฟ", "name": "Fo Fan", "meaning": "牙齒", "class": "Low", "phonetic": "f"},
    {"char": "ภ", "name": "Pho Sam-phao", "meaning": "帆船", "class": "Low", "phonetic": "ph"},
    {"char": "ม", "name": "Mo Ma", "meaning": "馬", "class": "Low", "phonetic": "m"},
    {"char": "ย", "name": "Yo Yak", "meaning": "巨人", "class": "Low", "phonetic": "y"},
    {"char": "ร", "name": "Ro Ruea", "meaning": "船", "class": "Low", "phonetic": "r"},
    {"char": "ล", "name": "Lo Ling", "meaning": "猴子", "class": "Low", "phonetic": "l"},
    {"char": "ว", "name": "Wo Waen", "meaning": "戒指", "class": "Low", "phonetic": "w"},
    {"char": "ฬ", "name": "Lo Chu-la", "meaning": "風箏", "class": "Low", "phonetic": "l"},
    {"char": "ฮ", "name": "Ho Nok-huk", "meaning": "貓頭鷹", "class": "Low", "phonetic": "h"}
]

# 轉成 DataFrame 並儲存
df = pd.DataFrame(thai_consonants_data)
df.to_csv('thai_consonants.csv', index=False, encoding='utf-8-sig')

print(f"完成！共匯入 {len(df)} 個子音。")