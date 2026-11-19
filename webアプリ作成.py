import streamlit as st
st.title('ディズニー旅行プラン作成アプリ')
st.write('ディズニーで最高の思い出をつくろう！')
st.write("あなたが行くパークを選んでください！")

#パークを選択
park = st.radio("どちらのパークに行きますか？",["東京ディズニーランド","東京ディズニーシー"])


text = st.text_input('今回あなたが乗りたいアトラクションは何ですか？')