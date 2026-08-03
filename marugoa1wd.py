import streamlit as st
import random
import time

# --- 頁面設定 (針對手機瀏覽優化) ---
st.set_page_config(
    page_title="蔡鴻謀的日文學習助手",
    page_icon="🇯🇵",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# --- 自訂 CSS 樣式優化手機介面 ---
st.markdown("""
    <style>
    .main {
        background-color: #F8F9FA;
    }
    .word-kanji {
        font-size: 42px;
        font-weight: bold;
        text-align: center;
        color: #2C3E50;
        margin-bottom: 5px;
    }
    .word-kana {
        font-size: 24px;
        text-align: center;
        color: #7F8C8D;
        margin-bottom: 5px;
    }
    .word-chinese {
        font-size: 22px;
        text-align: center;
        color: #16A085;
        font-weight: bold;
        margin-bottom: 20px;
    }
    .example-box {
        background-color: #FFFFFF;
        padding: 15px;
        border-radius: 10px;
        box-shadow: 0 2px 5px rgba(0,0,0,0.05);
        margin-top: 10px;
        margin-bottom: 20px;
    }
    .ex-jp {
        font-size: 18px;
        color: #2980B9;
        font-weight: bold;
    }
    .ex-kana {
        font-size: 15px;
        color: #95A5A6;
    }
    .ex-cn {
        font-size: 15px;
        color: #34495E;
    }
    </style>
""", unsafe_allow_html=True)

# --- 資料庫 ---
word_db = [
    # 1. にほんご
    ["1", "学生", "がくせい", "學生", "私は大学の学生です。", "わたしは だいがくの がくせいです。", "我是大學的學生。"],
    ["1", "先生", "せんせい", "老師", "山田先生は日本語を教えます。", "やまだせんせいは にほんごを おしえます。", "山田老師教日語。"],
    ["1", "受講者", "じゅこうしゃ", "上課的人、學員", "このクラスの受講者は二十人です。", "このクラスの じゅこうしゃは にじゅうにんです。", "這個班級有二十位學員。"],
    ["1", "皆さん", "みなさん", "各位、大家", "皆さん、こんにちは。", "みなさん、こんにちは。", "各位好。"],
    ["1", "皆", "みんな", "大家", "みんなで公園へ行きます。", "みんなで こうえんへ いきます。", "大家一起去公園。"],
    ["1", "友達", "ともだち", "朋友", "私の友達はアメリカに住んでいます。", "わたしの ともだちは あめりかに すんで います。", "我的朋友住在美國。"],
    ["1", "隣の人", "となりのひと", "鄰座的人、旁邊的人", "隣の人と話しました。", "となりのひとと はなしました。", "我和旁邊的人聊過天。"],
    ["1", "學校", "がっこう", "學校", "学校へ行きます。", "がっこうへ いきます。", "我去學校。"],
    ["1", "教室", "きょうしつ", "教室", "教室は三階にあります。", "きょうしつは さんがいに あります。", "教室在三樓。"],
    ["1", "授業", "じゅぎょう", "上課", "午後に日本語の授業があります。", "ごごに にほんごの じゅぎょうが あります。", "下午有日語課。"],
    ["1", "事務室", "じむしつ", "辦公室", "書類を事務室に出してください。", "しょるいを じむしつに だして ください。", "請把文件交到辦公室。"],
    ["1", "クラス", "くらす", "班級、課程", "私のクラスは三十人です。", "わたしの くらすは さんじゅうにんです。", "我的班有三十個人。"],
    ["1", "椅子", "いす", "椅子", "新しい椅子を買いました。", "あたらしい いすを かいました。", "我買了新椅子。"],
    ["1", "机", "つくえ", "書桌", "この机は大きいです。", "この つくえは おおきいです。", "這張書桌很大。"],
    ["1", "鉛筆", "えんぴつ", "鉛筆", "鉛筆で名前を書いてください。", "えんぴつで なまえを かいて ください。", "請用鉛筆寫名字。"],
    ["1", "ペン", "ぺん", "原子筆、鋼筆", "赤いペンを持っていますか。", "あかい ぺんを もって いますか。", "你有紅筆嗎？"],
    ["1", "消しゴム", "けしごむ", "橡皮擦", "消しゴムを貸してください。", "けしごむを かして ください。", "請借我橡皮擦。"],
    ["1", "ノート", "のーと", "筆記本", "このノートはとてもかわいいです。", "この のーとは とても かわいいです。", "這本筆記本很可愛。"],
    ["1", "辞書", "じしょ", "字典", "辞書で意味を調べます。", "じしょで いみを しらべます。", "我用字典查意思。"],
    ["1", "携帯電話", "けいたいでんわ", "手機", "携帯電話を忘れました。", "けいたいでんわを わすれました。", "我忘記帶手機了。"],
    ["1", "教科書", "きょうかしょ", "教科書、課本", "教科書を開けてください。", "きょうかしょを あけて ください。", "請打開課本。"],
    ["1", "ページ", "ぺーじ", "頁、頁數", "三ページを読んでください。", "さんぺーじを よんで ください。", "請讀第三頁。"],
    ["1", "コンピューター", "こんぴゅーたー", "電腦", "コンピューターで勉強します。", "こんぴゅーたーで べんきょうします。", "我用電腦學習。"],
    ["1", "ホワイトボード", "ほわいとぼーど", "白板", "ホワイトボードに書きます。", "ほわいとぼーどに かきます。", "寫在白板上。"],
    ["1", "問題", "もんだい", "問題、習題", "この問題は難しいです。", "この もんだいは むずかしいです。", "這個問題很難。"],
    ["1", "答え", "こたえ", "答案", "答えを知っていますか。", "こたえを しって いますか。", "你知道答案嗎？"],
    ["1", "番号", "ばんごう", "號碼", "電話番号を教えてください。", "でんわばんごうを おしえて ください。", "請告訴我電話號碼。"],
    ["1", "丸", "まる", "圈（正確符號）", "正しい答えに丸をつけてください。", "ただしい こたえに まるを つけて ください。", "請在正確答案上打圈。"],
    ["1", "罰", "ばつ", "叉（錯誤符號）", "間違いにばつをつけます。", "まちがいに ばつを つけます。", "在錯誤上打叉。"],
    ["1", "例", "れい", "例子", "例を見て答えてください。", "れいを みて こたえて ください。", "請看例子後回答。"],
    
    # 2. じこしょうかい
    ["2", "自己紹介", "じこしょうかい", "自我介紹", "はじめまして、自己紹介をします。", "はじめまして、 じこしょうかいを します。", "初次見面，我來做自我介紹。"],
    ["2", "自己紹介します", "じこしょうかいします", "做自我介紹", "クラスで自己紹介します。", "くらすで じこしょうかいします。", "在班上做自我介紹。"],
    ["2", "名前", "なまえ", "名字", "あなたの名前は何ですか。", "あなたの なまえは なんですか。", "你的名字是什麼？"],
    ["2", "私", "わたし", "我", "私は学生です。", "わたしは がくせいです。", "我是學生。"],
    ["2", "仕事", "しごと", "工作", "私には仕事があります。", "わたしには しごとが あります。", "我有工作。"],
    ["2", "医者", "いしゃ", "醫生", "医者に行きます。", "いしゃに いきます。", "去看醫生。"],
    ["2", "エンジニア", "えんじにあ", "工程師", "彼はエンジニアです。", "かれは えんじにあです。", "他是工程師。"],
    ["2", "会社員", "かいしゃいん", "公司職員", "私は会社員です。", "わたしは かいしゃいんです。", "我是公司職員。"],
    ["2", "家族", "かぞく", "家人", "私の家族は五人です。", "わたしの かぞくは ごにんです。", "我的家人有五口人。"],
    ["2", "父", "ちち", "父親（謙稱）", "父は公務員です。", "ちちは こうむいんです。", "我的父親是公務員。"],
    ["2", "母", "はは", "母親（謙稱）", "母は主婦です。", "ははは しゅふです。", "我的母親是家庭主婦。"],

    # 3. たべもの
    ["3", "食べ物", "たべもの", "食物", "日本の食べ物はおいしいです。", "にほんの たべものは おいしいです。", "日本的食物很好吃。"],
    ["3", "ご飯", "ごはん", "飯、餐", "毎日ご飯を食べます。", "まいにち ごはんを たべます。", "每天都吃飯。"],
    ["3", "パン", "ぱん", "麵包", "朝パンを食べました。", "あさ ぱんを たべました。", "早上吃了麵包。"],
    ["3", "魚", "さかな", "魚", "魚を焼いて食べます。", "さかなを やいて たべます。", "烤魚來吃。"],
    ["3", "肉", "にく", "肉", "肉をよく食べます。", "にくを よく たべます。", "常常吃肉。"],
    ["3", "野菜", "やさい", "蔬菜", "野菜をたくさん食べましょう。", "やさいを たくさん たべましょう。", "多吃蔬菜吧。"],
    ["3", "果物", "くだもの", "水果", "果物が好きです。", "くだものが すきです。", "我喜歡水果。"],
    ["3", "お茶", "おちゃ", "茶、日本茶", "熱いお茶を飲みます。", "あつい おちゃを のみます。", "喝熱茶。"],
    ["3", "コーヒー", "こーひー", "咖啡", "朝コーヒーを飲みます。", "あさ こーひーを のみます。", "早上喝咖啡。"],
    ["3", "水", "みず", "水", "水を飲みます。", "みずを のみます。", "喝水。"]
]

# --- Session State 初始化 ---
if 'page' not in st.session_state:
    st.session_state.page = 'menu'
if 'selected_lesson' not in st.session_state:
    st.session_state.selected_lesson = 'ALL'
if 'active_list' not in st.session_state:
    st.session_state.active_list = []
if 'current_idx' not in st.session_state:
    st.session_state.current_idx = 0

# --- 頁面 1：學習選單 ---
if st.session_state.page == 'menu':
    st.markdown("## 🇯🇵 蔡鴻謀的日文學習助手")
    st.markdown("---")
    
    if st.button("🔄 全範圍總複習", use_container_width=True, type="primary"):
        st.session_state.selected_lesson = 'ALL'
        st.session_state.active_list = list(word_db)
        random.shuffle(st.session_state.active_list)
        st.session_state.current_idx = 0
        st.session_state.page = 'study'
        st.rerun()
        
    st.markdown("### 選擇課程單元")
    lessons = sorted(list(set([w[0] for w in word_db])))
    
    cols = st.columns(3)
    for i, l in enumerate(lessons):
        with cols[i % 3]:
            if st.button(f"第 {l} 課", use_container_width=True):
                st.session_state.selected_lesson = l
                st.session_state.active_list = [w for w in word_db if w[0] == l]
                random.shuffle(st.session_state.active_list)
                st.session_state.current_idx = 0
                st.session_state.page = 'study'
                st.rerun()

# --- 頁面 2：自動播放學習畫面 ---
elif st.session_state.page == 'study':
    # 頂端控制列
    col1, col2 = st.columns([1, 1])
    with col1:
        if st.button("⬅ 返回選單", use_container_width=True):
            st.session_state.page = 'menu'
            st.rerun()
    with col2:
        if st.button("🔄 重新打亂", use_container_width=True):
            random.shuffle(st.session_state.active_list)
            st.session_state.current_idx = 0
            st.rerun()

    st.markdown("---")

    if not st.session_state.active_list:
        st.warning("此單元目前沒有資料！")
        if st.button("回選單"):
            st.session_state.page = 'menu'
            st.rerun()
    else:
        # 取得當前單字資料
        item = st.session_state.active_list[st.session_state.current_idx]
        # 結構: [lesson, kanji, kana, chinese, ex_jp, ex_kana, ex_cn]

        # 顯示單字與卡片
        st.markdown(f'<div class="word-kanji">{item[1]}</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="word-kana">{item[2]}</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="word-chinese">{item[3]}</div>', unsafe_allow_html=True)

        # 顯示例句區塊
        st.markdown(f"""
            <div class="example-box">
                <div class="ex-jp">🔊 {item[4]}</div>
                <div class="ex-kana">{item[5]}</div>
                <div class="ex-cn">💡 {item[6]}</div>
            </div>
        """, unsafe_allow_html=True)

        # 進度顯示
        st.text(f"進度：{st.session_state.current_idx + 1} / {len(st.session_state.active_list)}")

        # 內嵌 gTTS 語音撥放 (利用 HTML5 audio 讓手機瀏覽器直接發音)
        try:
            from gtts import gTTS
            import base64
            
            tts = gTTS(text=item[4], lang='ja')
            tts.save("temp.mp3")
            with open("temp.mp3", "rb") as f:
                audio_bytes = f.read()
            audio_base64 = base64.b64encode(audio_bytes).decode()
            
            audio_html = f"""
                <audio autoplay>
                    <source src="data:audio/mp3;base64,{audio_base64}" type="audio/mp3">
                </audio>
            """
            st.markdown(audio_html, unsafe_allow_html=True)
        except Exception as e:
            pass

        # 自動換頁計時 (4秒後自動跳到下一句並重新整理畫面)
        time.sleep(4.0)
        st.session_state.current_idx = (st.session_state.current_idx + 1) % len(st.session_state.active_list)
        st.rerun()
