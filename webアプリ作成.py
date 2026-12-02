import streamlit as st
import requests
import pandas as pd
import json

from openai import OpenAI
from datetime import datetime, date, timedelta

#①アプリの基本設定
st.set_page_config(
    page_title="ディズニー旅行プラン作成アプリ",
    page_icon="🏰",
    layout="wide"
)

st.title('ディズニー旅行プラン作成アプリ')
st.write('ディズニーで最高の思い出をつくろう！')

# ②APIキーの入力
st.subheader("🔑 AI接続設定")

api_key = st.text_input(
    "OpenAI APIキーを入力してください",
    type="password",
    placeholder="sk-...",
    help="APIキーは他人に公開しないでください。"
)

col1, col2 = st.columns(2)

with col1:
    if st.button("APIキーを確認"):
        if not api_key:
            st.warning("APIキーを入力してください。")
        else:
            try:
                client = OpenAI(api_key=api_key)
                client.models.list()

                st.session_state["api_key"] = api_key
                st.success("AIに接続できました！")

            except Exception:
                st.error(
                    "接続できませんでした。APIキーを確認してください。"
                )

with col2:
    if st.button("APIキーをリセット"):
        st.session_state.pop("api_key", None)
        st.rerun()

if "api_key" not in st.session_state:
    st.info("AIを利用するには、APIキーを確認してください。")

# ③ パークを選択
st.subheader("🎡 パークを選択")

park = st.radio("どちらのパークに行きますか？",
                ["東京ディズニーランド","東京ディズニーシー"],horizontal=True
                )

# Queue-TimesのパークID
PARK_IDS = {
    "東京ディズニーランド": 274,
    "東京ディズニーシー": 275
}

# ④ パークごとのアトラクション
if park == "東京ディズニーランド":
    park_info = {
        "name": "東京ディズニーランド",
        "attractions" : [
            "オムニバス",
            "ペニーアーケード",
            "ウエスタンリバー鉄道",
            "カリブの海賊",
            "ジャングルクルーズ：ワイルドライフ・エクスペディション",
            "スイスファミリー・ツリーハウス",
            "魅惑のチキルーム：スティッチ・プレゼンツ”アロハ・エ・コモ・マイ！”",
            "ウエスタンランド・シューティングギャラリー",
            "カントリーベア・シアター",
            "蒸気船マークトウェイン号",
            "トムソーヤ島いかだ",
            "ビッグサンダーマウンテン",
            "スプラッシュ・マウンテン",
            "ビーバーブラザーズのカヌー探検",
            "アリスのティーパーティー",
            "イッツ・ア・スモールワールド",
            "キャッスルカルーセル",
            "白雪姫と七人のこびと",
            "シンデレラのフェアリーテイル・ホール",
            "空飛ぶダンボ",
            "美女と野獣”魔法のものがたり”",
            "ピーターパン空の旅",
            "ピノキオの冒険旅行",
            "プーさんのハニーハント",
            "ホーンテッドマンション",
            "ミッキーのフィルハーマジック",
            "ガジェットのゴーコースター",
            "グーフィーのペイント＆プレイハウス",
            "チップとデールのツリーハウス",
            "トゥーンパーク",
            "ドナルドのボート",
            "ミニーの家",
            "ロジャーラビットのカートゥーンスピン",
            "シュガー・ラッシュ：スウィートレスキュー",
            "スター・ツアーズ：ザ・アドベンチャーズ・コンティニュー",
            "スティッチ・エンカウンター",
            "ベイマックスのハッピーライド",
            "モンスターズ・インク”ライド＆ゴーシーク！”",
        ]}

elif park == "東京ディズニーシー":
    park_info = {
        "name": "東京ディズニーシー",
        "attractions": [
            "ヴェネツィアン・ゴンドラ",
            "ソアリン：ファンタスティック・フライト",
            "ディズニーシー・トランジットスチーマーライン（メディテレーニアンハーバー）",
            "フォートレス・エクスプロレーション",
            "フォートレス・エクスプロレーション“ザ・レオナルドチャレンジ”",
            "タートル・トーク",
            "タワー・オブ・テラー",
            "ディズニーシー・エレクトリックレールウェイ（アメリカンウォーターフロント）",
            "ディズニーシー・トランジットスチーマーライン（アメリカンウォーターフロント）",
            "トイ・ストーリー・マニア！",
            "ビッグシティ・ヴィークル",
            "ディズニーシー・エレクトリックレールウェイ（ポートディスカバリー）",
            "ニモ＆フレンズ・シーライダー",
            "インディ・ジョーンズ・アドベンチャー：クリスタルスカルの魔宮",
            "ディズニーシー・トランジットスチーマーライン（ロストリバーデルタ）",
            "レイジングスピリッツ",
            "アナとエルサのフローズンジャーニー",
            "ピーターパンのネバーランドアドベンチャー",
            "フェアリー・ティンカーベルのビジーバギー",
            "ラプンツェルのランタンフェスティバル",
            "キャラバンカルーセル",
            "ジャスミンのフライングカーペット",
            "シンドバッド・ストーリーブック・ヴォヤッジ",
            "マジックランプシアター",
            "アリエルのプレイグラウンド",
            "ジャンピン・ジェリーフィッシュ",
            "スカットルのスクーター",
            "フランダーのフライングフィッシュコースター",
            "ブローフィッシュ・バルーンレース",
            "マーメイドラグーンシアター",
            "ワールプール",
            "海底２万マイル",
            "センター・オブ・ジ・アース",
        ]}
    
# ⑤ アトラクションを選択（最大10個）
st.subheader("🎢 乗りたいアトラクション")
selected_attractions = st.multiselect(
    "乗りたいアトラクションを選んでください（最大10個）",
    park_info["attractions"],
    max_selections=10
)

# ⑥ Queue-Timesからリアルタイム待ち時間を取得
@st.cache_data(ttl=300)
def get_wait_times(park_id):

    url = (
        f"https://queue-times.com/parks/"
        f"{park_id}/queue_times.json"
    )

    response = requests.get(url, timeout=15)
    response.raise_for_status()

    data = response.json()

    rides = {}

    # エリアごとのアトラクション
    for land in data.get("lands", []):

        for ride in land.get("rides", []):

            rides[ride["name"]] = {
                "wait_time": ride.get("wait_time"),
                "is_open": ride.get("is_open"),
                "area": land.get("name"),
                "last_updated": ride.get("last_updated")
            }

    # エリアに分類されていないアトラクション
    for ride in data.get("rides", []):

        rides[ride["name"]] = {
            "wait_time": ride.get("wait_time"),
            "is_open": ride.get("is_open"),
            "area": "エリア不明",
            "last_updated": ride.get("last_updated")
        }

    return rides

# ⑦ 待ち時間の表示
st.subheader("⏰ リアルタイム待ち時間")

if selected_attractions:

    if st.button("最新の待ち時間を取得"):

        try:

            # 古いデータを削除して再取得
            get_wait_times.clear()

            wait_data = get_wait_times(PARK_IDS[park])


            st.session_state["wait_data"] = wait_data
            st.session_state["wait_data_park"] = park

            st.success("待ち時間を取得しました！")

        except Exception as e:

            st.error(f"取得に失敗しました：{e}")

# 待ち時間の一覧表示
if (
    "wait_data" in st.session_state
    and st.session_state.get("wait_data_park") == park
):

    wait_data = st.session_state["wait_data"]

    st.write("選択したアトラクションの待ち時間")

    display_data = []

    for attraction in selected_attractions:

        display_data.append({
            "アトラクション": attraction,
            "取得状況": "APIデータからAIが照合します"
        })

    st.dataframe(
        pd.DataFrame(display_data),
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "※アトラクション名の照合は、AIプラン作成時に行います。"
    )

# ⑧ AIによる旅行プラン作成
st.subheader("🤖 AI旅行プラン作成")

start_time = st.time_input(
    "何時からパークを回りますか？",
    value=datetime.strptime("09:00", "%H:%M").time()
)


if st.button("✨ AIで旅行プランを作成", type="primary"):

    # APIキーの確認
    if "api_key" not in st.session_state:

        st.warning("先にAPIキーを確認してください。")

    # アトラクションの確認
    elif not selected_attractions:

        st.warning("アトラクションを選択してください。")

    # 待ち時間の確認
    elif (
        "wait_data" not in st.session_state
        or st.session_state.get("wait_data_park") != park
    ):

        st.warning("先に最新の待ち時間を取得してください。")

    else:

        try:

            client = OpenAI(
                api_key=st.session_state["api_key"]
            )

            wait_data = st.session_state["wait_data"]

            # APIから取得したアトラクション一覧
            api_rides = []

            for name, ride in wait_data.items():

                api_rides.append({
                    "name": name,
                    "area": ride["area"],
                    "wait_time": ride["wait_time"],
                    "is_open": ride["is_open"]
                })

            # ----------------------------------
            # AIに渡す情報
            # ----------------------------------

            prompt = f"""
あなたはディズニー旅行のプランナーです。

以下の情報を使って、乗りたいアトラクションの
おすすめの順番を考えてください。

【パーク】
{park}

【乗りたいアトラクション】
{json.dumps(selected_attractions, ensure_ascii=False)}

【現在取得できているアトラクション情報】
{json.dumps(api_rides, ensure_ascii=False)}

【条件】

1. 選択されたアトラクションをすべて含める。
2. 待ち時間が短いアトラクションを優先的に考える。
3. 同じエリアのアトラクションはできるだけまとめる。
4. 現在の待ち時間と運営状況を参考にする。
5. 休止中のアトラクションは最後にまとめる。
6. 日本語のアトラクション名とAPIの英語名を対応させる。
7. APIに存在しない場合はapi_nameをnullにする。
8. APIにない待ち時間やエリアを作らない。
9. 選択されていないアトラクションは追加しない。

【重要】
api_nameには、API一覧に存在する名前を
完全一致で入れてください。
一致するものがなければnullにしてください。

【出力形式】
必ず以下のJSON形式で出力してください。

{{
  "ordered_rides": [
    {{
      "attraction": "日本語のアトラクション名",
      "api_name": "API上の正確な名前またはnull",
      "reason": "この順番にした理由"
    }}
  ]
}}
"""

            # ----------------------------------
            # AIによる分析
            # ----------------------------------

            with st.spinner(
                "AIが待ち時間とエリアを分析しています..."
            ):

                response = client.chat.completions.create(
                    model="gpt-4o-mini",
                    messages=[
                        {
                            "role": "system",
                            "content": (
                                "あなたはディズニー旅行の "
                                "プラン作成を専門とするAIです。"
                                "必ず指定されたJSON形式で回答してください。"
                            )
                        },
                        {
                            "role": "user",
                            "content": prompt
                        }
                    ],
                    response_format={"type": "json_object"},
                    temperature=0.2
                )

                result = json.loads(
                    response.choices[0].message.content
                )

            # ----------------------------------
            # AIの結果を整理
            # ----------------------------------

            ordered_rides = result.get("ordered_rides", [])

            # 実際に選択したものだけを残す
            valid_rides = []

            for item in ordered_rides:

                if item.get("attraction") in selected_attractions:

                    if item["attraction"] not in [
                        x["attraction"] for x in valid_rides
                    ]:

                        valid_rides.append(item)

            # AIが出力しなかったものも追加
            for attraction in selected_attractions:

                if attraction not in [
                    x["attraction"] for x in valid_rides
                ]:

                    valid_rides.append({
                        "attraction": attraction,
                        "api_name": None,
                        "reason": "API情報を照合できなかったため、順番の参考として追加しました。"
                    })

            # ----------------------------------
            # 予定時刻を計算
            # ----------------------------------

            current_time = datetime.combine(
                date.today(),
                start_time
            )

            schedule = []

            for index, item in enumerate(valid_rides):

                attraction = item["attraction"]
                api_name = item.get("api_name")

                # AIが選んだAPI名が本当に存在するか確認
                ride = wait_data.get(api_name) if api_name else None

                # 2つ目以降は移動時間を10分と仮定
                if index > 0:
                    current_time += timedelta(minutes=10)

                arrival_time = current_time

                if ride and ride["is_open"] is False:

                    schedule.append({
                        "順番": index + 1,
                        "アトラクション": attraction,
                        "到着予定": arrival_time.strftime("%H:%M"),
                        "現在の待ち時間": "休止中",
                        "終了予定": "—",
                        "理由": item.get("reason", "")
                    })

                    continue

                if ride and isinstance(ride["wait_time"], (int, float)):

                    wait_time = ride["wait_time"]
                    wait_display = f"{wait_time}分"

                else:

                    # 待ち時間不明の場合は計画上20分と仮定
                    wait_time = 20
                    wait_display = "不明（計画上20分）"

                # 待ち時間と乗車時間を計算
                # 乗車時間は10分と仮定
                finish_time = (
                    arrival_time
                    + timedelta(minutes=wait_time + 10)
                )

                schedule.append({
                    "順番": index + 1,
                    "アトラクション": attraction,
                    "到着予定": arrival_time.strftime("%H:%M"),
                    "現在の待ち時間": wait_display,
                    "終了予定": finish_time.strftime("%H:%M"),
                    "理由": item.get("reason", "")
                })

                current_time = finish_time

            # ----------------------------------
            # 旅行プランの表示
            # ----------------------------------

            st.success("旅行プランが完成しました！")

            st.markdown(
                "# 🎉 あなたのディズニー旅行プラン"
            )

            st.markdown(f"### 📍 {park}")

            st.markdown(
                f"### 🕘 スタート時刻：{start_time.strftime('%H:%M')}"
            )

            st.dataframe(
                pd.DataFrame(schedule),
                use_container_width=True,
                hide_index=True
            )

            # ----------------------------------
            # 補足情報
            # ----------------------------------

            st.subheader("💡 AIからのアドバイス")

            for item in valid_rides:

                ride = wait_data.get(item.get("api_name"))

                if ride and ride["is_open"] is False:

                    st.warning(
                        f"{item['attraction']}：現在休止中です。"
                    )

                st.write(
                    f"**{item['attraction']}**"
                )

                st.write(item.get("reason", ""))

            st.info(
                "このプランは、現在の待ち時間を参考にした目安です。"
                "実際の待ち時間や移動時間は変化します。"
            )

            st.caption(
                "計算上の仮定：アトラクション間の移動10分、"
                "乗車時間10分、待ち時間不明の場合は20分。"
            )

        except Exception as e:

            st.error(
                f"プランを作成できませんでした：{e}"
            )

# ⑨ データ提供元
st.divider()

st.caption(
    "Wait time data powered by "
    "[Queue-Times.com](https://queue-times.com/)"
)

st.caption(
    "※待ち時間は外部サービスから取得した情報です。"
    "東京ディズニーリゾート公式の情報ではありません。"
)