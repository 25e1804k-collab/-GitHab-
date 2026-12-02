import streamlit as st
import requests
import pandas as pd
from datetime import datetime, date, timedelta

#①アプリの基本設定
st.set_page_config(
    page_title="ディズニー旅行プラン作成アプリ",
    page_icon="🏰",
    layout="wide"
)

st.title('ディズニー旅行プラン作成アプリ')
st.write('ディズニーで最高の思い出をつくろう！')

# ② パークを選択
st.subheader("🎡 パークを選択")

park = st.radio("どちらのパークに行きますか？",
                ["東京ディズニーランド","東京ディズニーシー"],horizontal=True
                )

# Queue-TimesのパークID
PARK_IDS = {
    "東京ディズニーランド": 274,
    "東京ディズニーシー": 275
}

# ③ パークごとのアトラクション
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

# 公式サイトのURL
OFFICIAL_URLS = {
    "東京ディズニーランド":
        "https://www.tokyodisneyresort.jp/tdl/attraction.html",

    "東京ディズニーシー":
        "https://www.tokyodisneyresort.jp/tds/attraction.html"
}

st.subheader("📖 アトラクションの紹介")

st.markdown(
    f"アトラクションの詳しい内容は、"
    f"[東京ディズニーリゾート公式サイト]({OFFICIAL_URLS[park]})"
    f"から確認できます。"
)

# ④ アトラクションを選択（最大10個）
st.subheader("🎢 乗りたいアトラクション")
selected_attractions = st.multiselect(
    "乗りたいアトラクションを選んでください（最大10個）",
    park_info["attractions"],
    max_selections=10
)

# ⑤ Queue-Timesからリアルタイム待ち時間を取得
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

# ⑥ 待ち時間の表示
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

# ⑦ Pythonによる旅行プラン作成
st.subheader("🎉 旅行プラン作成")

start_time = st.time_input(
    "何時からパークを回りますか？",
    value=datetime.strptime("09:00", "%H:%M").time()
)

if st.button("✨ 旅行プランを作成", type="primary"):

    if not selected_attractions:

        st.warning("アトラクションを選択してください。")

    elif (
        "wait_data" not in st.session_state
        or st.session_state.get("wait_data_park") != park
    ):

        st.warning("先に最新の待ち時間を取得してください。")

    else:

        wait_data = st.session_state["wait_data"]

        # アトラクション名を照合するための簡易対応表
        name_mapping = {
            "ビッグサンダーマウンテン": "Big Thunder Mountain",
            "スプラッシュ・マウンテン": "Splash Mountain",
            "プーさんのハニーハント": "Pooh's Hunny Hunt",
            "美女と野獣”魔法のものがたり”": "Enchanted Tale of Beauty and the Beast",
            "ソアリン：ファンタスティック・フライト": "Soaring: Fantastic Flight",
            "タワー・オブ・テラー": "Tower of Terror",
            "トイ・ストーリー・マニア！": "Toy Story Mania!",
            "センター・オブ・ジ・アース": "Journey to the Center of the Earth",
            "インディ・ジョーンズ・アドベンチャー：クリスタルスカルの魔宮": "Indiana Jones Adventure: Temple of the Crystal Skull",
            "レイジングスピリッツ": "Raging Spirits"
        }

        # 日本語名とAPI名を照合
        ride_info = []

        for attraction in selected_attractions:

            api_name = name_mapping.get(attraction)

            ride = wait_data.get(api_name) if api_name else None

            # 名前が一致しない場合は部分一致も確認
            if ride is None:

                for name, data in wait_data.items():

                    if attraction in name or name in attraction:
                        api_name = name
                        ride = data
                        break

            if ride is None:

                ride_info.append({
                    "attraction": attraction,
                    "area": "エリア不明",
                    "wait_time": 20,
                    "is_open": None,
                    "wait_display": "不明"
                })

            else:

                wait = ride.get("wait_time")

                if isinstance(wait, (int, float)):
                    wait_time = wait
                    wait_display = f"{wait}分"
                else:
                    wait_time = 20
                    wait_display = "不明（20分と仮定）"

                ride_info.append({
                    "attraction": attraction,
                    "area": ride.get("area", "エリア不明"),
                    "wait_time": wait_time,
                    "is_open": ride.get("is_open"),
                    "wait_display": wait_display
                })

        # 休止中と営業中に分ける
        open_rides = [
            ride for ride in ride_info
            if ride["is_open"] is not False
        ]

        closed_rides = [
            ride for ride in ride_info
            if ride["is_open"] is False
        ]

        # 待ち時間とエリアを考慮して順番を決定
        ordered_rides = []

        remaining = open_rides.copy()
        current_area = None

        while remaining:

            # 最初は待ち時間が短いものを選ぶ
            if current_area is None:

                next_ride = min(
                    remaining,
                    key=lambda x: x["wait_time"]
                )

            else:

                # 同じエリアなら優先する
                same_area = [
                    ride for ride in remaining
                    if ride["area"] == current_area
                    and current_area != "エリア不明"
                ]

                if same_area:

                    next_ride = min(
                        same_area,
                        key=lambda x: x["wait_time"]
                    )

                else:

                    next_ride = min(
                        remaining,
                        key=lambda x: x["wait_time"]
                    )

            ordered_rides.append(next_ride)

            current_area = next_ride["area"]

            remaining.remove(next_ride)

        # 休止中のアトラクションを最後に追加
        ordered_rides.extend(closed_rides)

        # 予定時刻を計算
        current_time = datetime.combine(
            date.today(),
            start_time
        )

        schedule = []

        for index, ride in enumerate(ordered_rides):

            # 2つ目以降は移動時間を10分と仮定
            if index > 0:
                current_time += timedelta(minutes=10)

            arrival_time = current_time

            if ride["is_open"] is False:

                schedule.append({
                    "順番": index + 1,
                    "エリア": ride["area"],
                    "アトラクション": ride["attraction"],
                    "到着予定": arrival_time.strftime("%H:%M"),
                    "現在の待ち時間": "休止中",
                    "終了予定": "—"
                })

                continue

            wait_time = ride["wait_time"]

            # 乗車時間は10分と仮定
            finish_time = (
                arrival_time
                + timedelta(minutes=wait_time + 10)
            )

            schedule.append({
                "順番": index + 1,
                "エリア": ride["area"],
                "アトラクション": ride["attraction"],
                "到着予定": arrival_time.strftime("%H:%M"),
                "現在の待ち時間": ride["wait_display"],
                "終了予定": finish_time.strftime("%H:%M")
            })

            current_time = finish_time

        # 旅行プランの表示
        st.success("旅行プランが完成しました！")

        st.markdown("# 🎉 あなたのディズニー旅行プラン")
        st.markdown(f"### 📍 {park}")
        st.markdown(
            f"### 🕘 スタート時刻：{start_time.strftime('%H:%M')}"
        )

        st.dataframe(
            pd.DataFrame(schedule),
            use_container_width=True,
            hide_index=True
        )

        # アドバイスの表示
        st.subheader("💡 プラン作成のポイント")

        st.write(
            "・待ち時間が短いアトラクションを優先しました。"
        )

        st.write(
            "・同じエリアのアトラクションをできるだけまとめました。"
        )

        st.write(
            "・休止中のアトラクションは最後にまとめました。"
        )

        st.info(
            "このプランは現在の待ち時間を参考にした目安です。"
            "実際の待ち時間や移動時間は変化します。"
        )

        st.caption(
            "計算上の仮定：アトラクション間の移動10分、"
            "乗車時間10分、待ち時間不明の場合は20分。"
        )

# ⑧ データ提供元
st.divider()

st.caption(
    "Wait time data powered by "
    "[Queue-Times.com](https://queue-times.com/)"
)

st.caption(
    "※待ち時間は外部サービスから取得した情報です。"
    "東京ディズニーリゾート公式の情報ではありません。"
)