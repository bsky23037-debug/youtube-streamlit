
import streamlit as st
import numpy as np
import pandas as pd 
from PIL import Image
import time

latest_iteration = st.empty()
bar = st.progress(0)

'start!!'
for i in range(100):
    latest_iteration.text(f'Iteration {i + 1}')
    bar.progress(i + 1)
    time.sleep(0.1)


'done!!'
if st.checkbox('Show Image'):
    img = Image.open('prapic.jpg')
    st.image(img, caption='オデだよー', use_container_width=True)

option = st.selectbox(
    'あなたがすきな数字を教えてください',  
    list(range(1,11))
)

left_column, right_column = st.columns(2)
left_column.button('右カラムに文字を表示')
if st.button:
    right_column.write("ここは右カラムです")

expander=st.expander('問い合わせ')
expander.write('問い合わせ内容を書く')
condition =st.slider('あなたの調子を教えてください', 1, 10, 5)
'コンディションは', condition, 'です'

option2 = st.text_input('あなたの趣味を教えてください')
"あなたの趣味は",option2,"です"
st.write('あなたが好きな数字は' ,option,'です')
st.title('mamamam')
st.write("datefile")

df = pd.DataFrame({
    '一列目': [1,2,3,4]}    
)
st.dataframe(df.style.highlight_max(axis=0), width=100,height=100)

df2 = pd.DataFrame(
    np.random.rand(20,3),
    columns=["a","b","c"]
)
st.line_chart(df2)

df3 = pd.DataFrame(
    np.random.rand(100,2)/[50,50] + [35.69, 139.70],
    columns=["lat","lon"])

st.map(df3)