
import streamlit as st
import requests
from datetime import datetime, timedelta


# ==========================================
# ① アプリの基本設定
# ==========================================

st.set_page_config(
    page_title="ディズニー旅行プラン作成アプリ",
    page_icon="🏰",
    layout="wide"
)

st.title("🏰 ディズニー旅行プラン作成アプリ")
st.write("ディズニーで最高の思い出をつくろう！")
st.write("行きたいアトラクションを選択して、自分だけの旅行プランを作成しよう！")


# ==========================================
# ② パークID
# ==========================================

PARK_IDS = {
    "東京ディズニーランド": 274,
    "東京ディズニーシー": 275
}


# ==========================================
# ③ アトラクション一覧
# ==========================================

ATTRACTIONS = {
    "東京ディズニーランド": [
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
        "モンスターズ・インク”ライド＆ゴーシーク！”"
    ],

    "東京ディズニーシー": [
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
        "センター・オブ・ジ・アース"
    ]
}


# ==========================================
# ④ 日本語名とQueue-Timesの英語名の対応
# ==========================================

name_mapping = {
    # 東京ディズニーランド
    "オムニバス": "Omnibus",
    "ペニーアーケード": "Penny Arcade",
    "ウエスタンリバー鉄道": "Western River Railroad",
    "カリブの海賊": "Pirates of the Caribbean",
    "ジャングルクルーズ：ワイルドライフ・エクスペディション": "Jungle Cruise",
    "スイスファミリー・ツリーハウス": "Swiss Family Treehouse",
    "魅惑のチキルーム：スティッチ・プレゼンツ”アロハ・エ・コモ・マイ！”": "The Enchanted Tiki Room",
    "ウエスタンランド・シューティングギャラリー": "Westernland Shootin' Gallery",
    "カントリーベア・シアター": "Country Bear Theater",
    "蒸気船マークトウェイン号": "Mark Twain Riverboat",
    "トムソーヤ島いかだ": "Tom Sawyer Island Rafts",
    "ビッグサンダーマウンテン": "Big Thunder Mountain",
    "スプラッシュ・マウンテン": "Splash Mountain",
    "ビーバーブラザーズのカヌー探検": "Beaver Brothers Explorer Canoes",
    "アリスのティーパーティー": "Alice's Tea Party",
    "イッツ・ア・スモールワールド": "it's a small world",
    "キャッスルカルーセル": "Castle Carrousel",
    "白雪姫と七人のこびと": "Snow White's Adventures",
    "シンデレラのフェアリーテイル・ホール": "Cinderella's Fairy Tale Hall",
    "空飛ぶダンボ": "Dumbo The Flying Elephant",
    "美女と野獣”魔法のものがたり”": "Enchanted Tale of Beauty and the Beast",
    "ピーターパン空の旅": "Peter Pan's Flight",
    "ピノキオの冒険旅行": "Pinocchio's Daring Journey",
    "プーさんのハニーハント": "Pooh's Hunny Hunt",
    "ホーンテッドマンション": "Haunted Mansion",
    "ミッキーのフィルハーマジック": "Mickey's PhilharMagic",
    "ガジェットのゴーコースター": "Gadget's Go Coaster",
    "グーフィーのペイント＆プレイハウス": "Goofy's Paint 'n' Play House",
    "チップとデールのツリーハウス": "Chip 'n Dale's Treehouse",
    "トゥーンパーク": "Toon Park",
    "ドナルドのボート": "Donald's Boat",
    "ミニーの家": "Minnie's House",
    "ロジャーラビットのカートゥーンスピン": "Roger Rabbit's Car Toon Spin",
    "シュガー・ラッシュ：スウィートレスキュー": None,
    "スター・ツアーズ：ザ・アドベンチャーズ・コンティニュー": "Star Tours",
    "スティッチ・エンカウンター": "Stitch Encounter",
    "ベイマックスのハッピーライド": "The Happy Ride with Baymax",
    "モンスターズ・インク”ライド＆ゴーシーク！”": "Monsters, Inc. Ride & Go Seek!",

    # 東京ディズニーシー
    "ヴェネツィアン・ゴンドラ": "Venetian Gondolas",
    "ソアリン：ファンタスティック・フライト": "Soaring: Fantastic Flight",
    "ディズニーシー・トランジットスチーマーライン（メディテレーニアンハーバー）": "DisneySea Transit Steamer Line",
    "フォートレス・エクスプロレーション": "Fortress Explorations",
    "フォートレス・エクスプロレーション“ザ・レオナルドチャレンジ”": None,
    "タートル・トーク": "Turtle Talk",
    "タワー・オブ・テラー": "Tower of Terror",
    "ディズニーシー・エレクトリックレールウェイ（アメリカンウォーターフロント）": "DisneySea Electric Railway",
    "ディズニーシー・トランジットスチーマーライン（アメリカンウォーターフロント）": "DisneySea Transit Steamer Line",
    "トイ・ストーリー・マニア！": "Toy Story Mania!",
    "ビッグシティ・ヴィークル": "Big City Vehicles",
    "ディズニーシー・エレクトリックレールウェイ（ポートディスカバリー）": "DisneySea Electric Railway",
    "ニモ＆フレンズ・シーライダー": "Nemo & Friends SeaRider",
    "インディ・ジョーンズ・アドベンチャー：クリスタルスカルの魔宮": "Indiana Jones Adventure: Temple of the Crystal Skull",
    "ディズニーシー・トランジットスチーマーライン（ロストリバーデルタ）": "DisneySea Transit Steamer Line",
    "レイジングスピリッツ": "Raging Spirits",
    "アナとエルサのフローズンジャーニー": "Anna and Elsa's Frozen Journey",
    "ピーターパンのネバーランドアドベンチャー": "Peter Pan's Never Land Adventure",
    "フェアリー・ティンカーベルのビジーバギー": "Fairy Tinker Bell's Busy Buggies",
    "ラプンツェルのランタンフェスティバル": "Rapunzel's Lantern Festival",
    "キャラバンカルーセル": "Caravan Carousel",
    "ジャスミンのフライングカーペット": "Jasmine's Flying Carpets",
    "シンドバッド・ストーリーブック・ヴォヤッジ": "Sindbad's Storybook Voyage",
    "マジックランプシアター": "The Magic Lamp Theater",
    "アリエルのプレイグラウンド": "Ariel's Playground",
    "ジャンピン・ジェリーフィッシュ": "Jumpin' Jellyfish",
    "スカットルのスクーター": "Scuttle's Scooters",
    "フランダーのフライングフィッシュコースター": "Flounder's Flying Fish Coaster",
    "ブローフィッシュ・バルーンレース": "Blowfish Balloon Race",
    "マーメイドラグーンシアター": "Mermaid Lagoon Theater",
    "ワールプール": "The Whirlpool",
    "海底２万マイル": "20,000 Leagues Under the Sea",
    "センター・オブ・ジ・アース": "Journey to the Center of the Earth"
}


# ==========================================
# ⑤ Queue-Timesから待ち時間を取得する
# ==========================================

def get_wait_times(park_id):

    url = f"https://queue-times.com/parks/{park_id}/queue_times.json"

    try:
        response = requests.get(url, timeout=15)
        response.raise_for_status()

        data = response.json()

        wait_data = {}

        # エリアごとのアトラクション情報を取得
        for land in data.get("lands", []):

            area_name = land.get("name", "エリア不明")

            for ride in land.get("rides", []):

                ride_name = ride.get("name")

                if ride_name:
                    wait_data[ride_name] = {
                        "area": area_name,
                        "wait_time": ride.get("wait_time"),
                        "is_open": ride.get("is_open")
                    }

        # landsがない形式の場合にも対応
        for ride in data.get("rides", []):

            ride_name = ride.get("name")

            if ride_name and ride_name not in wait_data:
                wait_data[ride_name] = {
                    "area": "エリア不明",
                    "wait_time": ride.get("wait_time"),
                    "is_open": ride.get("is_open")
                }

        return wait_data

    except requests.exceptions.RequestException as e:
        st.error(f"待ち時間を取得できませんでした。通信状況を確認してください。")
        st.caption(str(e))
        return None

    except ValueError:
        st.error("待ち時間のデータを読み取れませんでした。")
        return None


# ==========================================
# ⑥ パークを選択する
# ==========================================

st.subheader("🎢 行きたいパークを選択")

park = st.radio(
    "どちらのパークに行きますか？",
    ["東京ディズニーランド", "東京ディズニーシー"],
    horizontal=True
)


# ==========================================
# ⑦ アトラクションを選択する
# ==========================================

st.subheader("🎠 行きたいアトラクションを選択")

selected_attractions = st.multiselect(
    "行きたいアトラクションを選んでください（最大10個）",
    ATTRACTIONS[park],
    max_selections=10
)

if selected_attractions:
    st.write("選択したアトラクション：")

    for attraction in selected_attractions:
        st.write("・" + attraction)

else:
    st.info("まずは行きたいアトラクションを選択してください。")


# ==========================================
# ⑧ 待ち時間を取得する
# ==========================================

st.subheader("⏰ 現在の待ち時間")

if st.button("待ち時間を取得・更新"):

    park_id = PARK_IDS[park]

    with st.spinner("待ち時間を取得しています..."):

        wait_data = get_wait_times(park_id)

    if wait_data is not None:
        st.session_state["wait_data"] = wait_data
        st.session_state["wait_data_park"] = park

        st.success("待ち時間を取得しました！")


# ==========================================
# ⑨ 選択したアトラクションの待ち時間を表示
# ==========================================

if (
    "wait_data" in st.session_state
    and st.session_state.get("wait_data_park") == park
):

    wait_data = st.session_state["wait_data"]

    if selected_attractions:

        st.write("### 選択したアトラクションの待ち時間")

        display_data = []

        for attraction in selected_attractions:

            api_name = name_mapping.get(attraction)
            info = wait_data.get(api_name) if api_name else None

            if info is not None:

                wait_time = info["wait_time"]

                if info["is_open"] is False:
                    wait_display = "休止中"
                elif wait_time is None:
                    wait_display = "不明"
                else:
                    wait_display = f"{wait_time}分"

                display_data.append({
                    "アトラクション": attraction,
                    "エリア": info["area"],
                    "待ち時間": wait_display
                })

            else:

                display_data.append({
                    "アトラクション": attraction,
                    "エリア": "不明",
                    "待ち時間": "不明"
                })

        st.dataframe(
            display_data,
            use_container_width=True,
            hide_index=True
        )


# ==========================================
# ⑩ Pythonによる旅行プラン作成
# ==========================================

st.subheader("🗓️ 旅行プランを作成")

if st.button("旅行プランを作成"):

    if not selected_attractions:

        st.warning("アトラクションを選択してください。")

    elif (
        "wait_data" not in st.session_state
        or st.session_state.get("wait_data_park") != park
    ):

        st.warning("先に「待ち時間を取得・更新」を押してください。")

    else:

        wait_data = st.session_state["wait_data"]

        ride_info = []

        # 選択したアトラクションの情報を整理
        for attraction in selected_attractions:

            api_name = name_mapping.get(attraction)

            info = wait_data.get(api_name) if api_name else None

            if info is None:

                ride_info.append({
                    "name": attraction,
                    "area": "エリア不明",
                    "wait_time": 20,
                    "is_open": None,
                    "wait_display": "不明"
                })

            else:

                wait_time = info["wait_time"]
                is_open = info["is_open"]

                if wait_time is None:
                    wait_time = 20

                if is_open is False:
                    wait_display = "休止中"
                elif info["wait_time"] is None:
                    wait_display = "不明"
                else:
                    wait_display = f"{wait_time}分"

                ride_info.append({
                    "name": attraction,
                    "area": info["area"],
                    "wait_time": wait_time,
                    "is_open": is_open,
                    "wait_display": wait_display
                })

        # --------------------------------------
        # 回る順番を決める
        # --------------------------------------

        open_rides = [
            ride for ride in ride_info
            if ride["is_open"] is not False
        ]

        closed_rides = [
            ride for ride in ride_info
            if ride["is_open"] is False
        ]

        # 待ち時間が短いものを最初の候補にする
        ordered_rides = []

        if open_rides:

            first_ride = min(
                open_rides,
                key=lambda x: x["wait_time"]
            )

            ordered_rides.append(first_ride)
            open_rides.remove(first_ride)

            current_area = first_ride["area"]

            # できるだけ同じエリアを続ける
            while open_rides:

                same_area_rides = [
                    ride for ride in open_rides
                    if ride["area"] == current_area
                    and current_area != "エリア不明"
                ]

                if same_area_rides:

                    next_ride = min(
                        same_area_rides,
                        key=lambda x: x["wait_time"]
                    )

                else:

                    next_ride = min(
                        open_rides,
                        key=lambda x: x["wait_time"]
                    )

                ordered_rides.append(next_ride)
                open_rides.remove(next_ride)

                current_area = next_ride["area"]

        # 休止中のアトラクションは最後に追加
        ordered_rides.extend(closed_rides)

        # --------------------------------------
        # 時刻を計算する
        # --------------------------------------

        current_time = datetime.strptime("09:00", "%H:%M")

        schedule = []

        for i, ride in enumerate(ordered_rides):

            # 休止中の場合
            if ride["is_open"] is False:

                schedule.append({
                    "順番": i + 1,
                    "時間": "未定",
                    "アトラクション": ride["name"],
                    "エリア": ride["area"],
                    "待ち時間": "休止中"
                })

                continue

            # 移動時間を10分と仮定
            if i > 0:
                current_time += timedelta(minutes=10)

            arrival_time = current_time.strftime("%H:%M")

            # 待ち時間を加える
            current_time += timedelta(
                minutes=ride["wait_time"]
            )

            # 乗車時間を10分と仮定
            current_time += timedelta(minutes=10)

            finish_time = current_time.strftime("%H:%M")

            schedule.append({
                "順番": i + 1,
                "時間": f"{arrival_time}～{finish_time}",
                "アトラクション": ride["name"],
                "エリア": ride["area"],
                "待ち時間": ride["wait_display"]
            })

        # --------------------------------------
        # プランを表示する
        # --------------------------------------

        st.success("旅行プランが完成しました！")

        st.write("### 🏰 あなたの旅行プラン")

        st.dataframe(
            schedule,
            use_container_width=True,
            hide_index=True
        )

        st.write("### 💡 プランの作成方法")

        st.write(
            "・待ち時間が短いアトラクションを優先しています。"
        )

        st.write(
            "・できるだけ同じエリアのアトラクションを続けています。"
        )

        st.write(
            "・休止中のアトラクションは最後に表示しています。"
        )

        st.write(
            "・移動時間は10分、乗車時間は10分として計算しています。"
        )

        st.write(
            "・待ち時間が取得できないアトラクションは、計算上20分として扱っています。"
        )

        st.caption(
            "※このプランは目安です。実際の待ち時間や移動時間とは異なる場合があります。"
        )


# ==========================================
# ⑪ アトラクションの紹介
# ==========================================

st.divider()

st.subheader("📖 アトラクションの紹介")

if park == "東京ディズニーランド":

    st.markdown(
        "[東京ディズニーランド公式サイト](https://www.tokyodisneyresort.jp/tdl/attraction.html)"
    )

else:

    st.markdown(
        "[東京ディズニーシー公式サイト](https://www.tokyodisneyresort.jp/tds/attraction.html)"
    )


# ==========================================
# ⑫ 注意事項
# ==========================================

st.divider()

st.caption(
    "待ち時間の情報はQueue-Timesから取得しています。"
)

st.caption(
    "このアプリは個人制作のものであり、東京ディズニーリゾートの公式アプリではありません。"
)
