
/* =========================================
   SIMPLETEXT - JAVASCRIPT
   Enhanced Dashboard Version
========================================= */

const translations = {

    en: {
        /* Navigation */
        navHome: "Home",
        navHow: "How It Works",
        navAbout: "About",
        language: "العربية",
        getStarted: "Get Started",

        /* Sidebar */
        menuTitle: "WORKSPACE",
        dashboard: "Dashboard",
        simplifier: "Text Simplifier",
        howLink: "How It Works",
        aboutLink: "About Project",
        modelStatus: "MODEL INFORMATION",
        modelDescription: "Sequence-to-Sequence NLP",

        /* Hero */
        heroBadge: "AI-Powered Text Simplification",
        heroTitle: "Understand More. Simplify Everything.",
        heroDescription: "Make complex English texts easier to understand. Transform difficult sentences into clear, simple language while preserving their original meaning.",
        startNow: "Start Simplifying",
        learnMore: "Learn More",
        feature1: "Easy to use",
        feature2: "Meaning preservation",
        feature3: "Reader-friendly",

        /* Preview */
        smartAI: "Smart AI",
        smartDesc: "Simpler language",
        previewTitle: "Text Transformation",
        originalText: "Original Text",
        simplifiedText: "Simplified Text",
        previewOriginal: "The implementation of innovative methodologies facilitates substantial improvements.",
        previewSimple: "Using new methods helps make things much better.",
        previewFooter: "Designed for better understanding",
        clearText: "Clear Text",
        clearDesc: "Easier to understand",

        /* Workspace */
        workspaceTag: "YOUR WORKSPACE",
        workspaceTitle: "Make Your Text Simple.",
        workspaceDescription: "Enter your English text and let our AI assistant help make it easier to understand.",
        editorTitle: "Text Simplifier",
        editorSubtitle: "Enter the text you want to simplify below.",
        readyStatus: "Ready to use",
        inputHeading: "Original Text",
        outputHeading: "Simplified Text",
        inputPlaceholder: "Paste or type your complex English text here...",
        clearBtn: "Clear text",
        sampleBtn: "Try a sample text",
        emptyTitle: "Your simplified text will appear here",
        emptyDescription: "Enter your text and click the simplify button to get an easier version.",
        resultFooter: "Your result will appear here",
        copyBtn: "Copy result",
        privacyNote: "Your text is processed by the AI model.",
        simplifyBtn: "Simplify Text",

        /* How it works */
        howTag: "HOW IT WORKS",
        howTitle: "Simple Steps. Clear Results.",
        howDescription: "A straightforward process designed to make complex English easier to understand.",
        step1Title: "Enter Your Text",
        step1Description: "Paste or type the complex English text you want to simplify.",
        step2Title: "AI Processing",
        step2Description: "The language model processes the input and generates simpler text.",
        step3Title: "Get Your Result",
        step3Description: "Read, compare, and copy the simplified version.",

        /* About */
        aboutTag: "ABOUT THE PROJECT",
        aboutTitle: "Making Knowledge Accessible to Everyone.",
        aboutDescription: "Text Simplification Assistant is an NLP-based project designed to help non-native English readers understand complex texts more easily. It uses a fine-tuned FLAN-T5 language model to generate simpler versions while aiming to preserve the original meaning.",
        aboutPoint1: "Natural Language Processing (NLP)",
        aboutPoint2: "FLAN-T5 Sequence-to-Sequence Model",
        aboutPoint3: "English Text Simplification",
        aboutCaption: "Language made easier.",

        /* Footer */
        footerText: "Making complex English easier to understand.",
        rights: "All rights reserved.",

        /* Messages */
        emptyInput: "Please enter some English text first.",
        backendMessage: "The backend could not provide a simplification result.",
        copied: "Result copied successfully!",
        copyFailed: "Unable to copy the result.",
        sampleText: "The implementation of innovative educational methodologies facilitates substantial improvements in students' comprehension and academic performance.",
        clearMessage: "The text has been cleared."
    },

    ar: {
        /* Navigation */
        navHome: "الرئيسية",
        navHow: "كيف يعمل",
        navAbout: "عن المشروع",
        language: "English",
        getStarted: "ابدأ الآن",

        /* Sidebar */
        menuTitle: "مساحة العمل",
        dashboard: "لوحة التحكم",
        simplifier: "تبسيط النصوص",
        howLink: "كيف يعمل النظام",
        aboutLink: "عن المشروع",
        modelStatus: "معلومات الموديل",
        modelDescription: "معالجة اللغات الطبيعية",

        /* Hero */
        heroBadge: "تبسيط النصوص باستخدام الذكاء الاصطناعي",
        heroTitle: "افهم أكثر. واجعل النصوص أبسط.",
        heroDescription: "حوّل النصوص الإنجليزية المعقدة إلى لغة واضحة وسهلة الفهم، مع الحفاظ على المعنى الأصلي قدر الإمكان.",
        startNow: "ابدأ التبسيط",
        learnMore: "اعرف المزيد",
        feature1: "سهل الاستخدام",
        feature2: "الحفاظ على المعنى",
        feature3: "مناسب للقراء",

        /* Preview */
        smartAI: "ذكاء اصطناعي",
        smartDesc: "لغة أكثر بساطة",
        previewTitle: "تحويل النصوص",
        originalText: "النص الأصلي",
        simplifiedText: "النص المبسط",
        previewOriginal: "يساعد تطبيق الأساليب المبتكرة على تحقيق تحسينات كبيرة.",
        previewSimple: "استخدام طرق جديدة يساعد على جعل الأشياء أفضل.",
        previewFooter: "مصمم لتحسين الفهم",
        clearText: "نص واضح",
        clearDesc: "أسهل في الفهم",

        /* Workspace */
        workspaceTag: "مساحة العمل",
        workspaceTitle: "اجعل نصك أكثر بساطة.",
        workspaceDescription: "أدخل النص الإنجليزي ودع مساعد الذكاء الاصطناعي يساعدك على فهمه بسهولة أكبر.",
        editorTitle: "مبسط النصوص",
        editorSubtitle: "أدخل النص الذي تريد تبسيطه بالأسفل.",
        readyStatus: "جاهز للاستخدام",
        inputHeading: "النص الأصلي",
        outputHeading: "النص المبسط",
        inputPlaceholder: "الصق أو اكتب النص الإنجليزي المعقد هنا...",
        clearBtn: "مسح النص",
        sampleBtn: "جرّب نصًا تجريبيًا",
        emptyTitle: "سيظهر النص المبسط هنا",
        emptyDescription: "أدخل النص واضغط على زر التبسيط للحصول على نسخة أسهل.",
        resultFooter: "ستظهر النتيجة هنا",
        copyBtn: "نسخ النتيجة",
        privacyNote: "تتم معالجة النص بواسطة نموذج الذكاء الاصطناعي.",
        simplifyBtn: "تبسيط النص",

        /* How it works */
        howTag: "كيف يعمل النظام",
        howTitle: "خطوات بسيطة. نتائج واضحة.",
        howDescription: "عملية سهلة مصممة لجعل النصوص الإنجليزية المعقدة أكثر وضوحًا.",
        step1Title: "أدخل النص",
        step1Description: "الصق أو اكتب النص الإنجليزي المعقد الذي تريد تبسيطه.",
        step2Title: "معالجة الذكاء الاصطناعي",
        step2Description: "يعالج النموذج النص المدخل وينشئ نسخة أكثر بساطة.",
        step3Title: "احصل على النتيجة",
        step3Description: "اقرأ وقارن وانسخ النسخة المبسطة.",

        /* About */
        aboutTag: "عن المشروع",
        aboutTitle: "جعل المعرفة متاحة للجميع.",
        aboutDescription: "مساعد تبسيط النصوص هو مشروع يعتمد على معالجة اللغات الطبيعية، ويهدف إلى مساعدة غير الناطقين باللغة الإنجليزية على فهم النصوص المعقدة بسهولة أكبر. يستخدم المشروع نموذج FLAN-T5 بعد ضبطه لإنتاج نصوص أبسط مع محاولة الحفاظ على المعنى الأصلي.",
        aboutPoint1: "معالجة اللغات الطبيعية (NLP)",
        aboutPoint2: "نموذج FLAN-T5 من نوع Sequence-to-Sequence",
        aboutPoint3: "تبسيط النصوص الإنجليزية",
        aboutCaption: "لغة أسهل للجميع.",

        /* Footer */
        footerText: "نجعل النصوص الإنجليزية المعقدة أسهل في الفهم.",
        rights: "جميع الحقوق محفوظة.",

        /* Messages */
        emptyInput: "من فضلك أدخل نصًا باللغة الإنجليزية أولًا.",
        backendMessage: "تعذر على الخادم إرجاع نتيجة تبسيط.",
        copied: "تم نسخ النتيجة بنجاح!",
        copyFailed: "تعذر نسخ النتيجة.",
        sampleText: "The implementation of innovative educational methodologies facilitates substantial improvements in students' comprehension and academic performance.",
        clearMessage: "تم مسح النص."
    }

};


/* =========================================
   ELEMENTS
========================================= */

const languageBtn = document.getElementById("languageBtn");
const inputText = document.getElementById("inputText");
const charCount = document.getElementById("charCount");

const clearBtn = document.getElementById("clearBtn");
const sampleBtn = document.getElementById("sampleBtn");
const simplifyBtn = document.getElementById("simplifyBtn");
const copyBtn = document.getElementById("copyBtn");

const emptyState = document.getElementById("emptyState");
const resultText = document.getElementById("resultText");
const messageBox = document.getElementById("messageBox");

const mobileMenu = document.getElementById("mobileMenu");
const navLinks = document.querySelector(".nav-links");

const sidebarLinks = document.querySelectorAll(".sidebar-link");

let currentLanguage = "en";


/* =========================================
   TRANSLATION
========================================= */

function updateLanguage(language) {

    if (!translations[language]) return;

    currentLanguage = language;

    document.documentElement.lang = language;
    document.documentElement.dir = language === "ar" ? "rtl" : "ltr";

    document.querySelectorAll("[data-i18n]").forEach(element => {

        const key = element.getAttribute("data-i18n");

        if (translations[language][key]) {
            element.textContent = translations[language][key];
        }

    });

    document.querySelectorAll("[data-placeholder]").forEach(element => {

        const key = element.getAttribute("data-placeholder");

        if (translations[language][key]) {
            element.placeholder = translations[language][key];
        }

    });

    if (languageBtn) {

        languageBtn.setAttribute(
            "aria-label",
            language === "en" ? "Switch to Arabic" : "Switch to English"
        );

    }

    updateCounter();
    hideMessage();

}


/* Language Toggle */

if (languageBtn) {

    languageBtn.addEventListener("click", () => {

        const newLanguage = currentLanguage === "en" ? "ar" : "en";

        updateLanguage(newLanguage);

    });

}


/* =========================================
   SIDEBAR NAVIGATION
========================================= */

function setActiveSidebarLink(link) {

    sidebarLinks.forEach(item => {
        item.classList.remove("active");
    });

    if (link) {
        link.classList.add("active");
    }

}


/* Click Sidebar Links */

sidebarLinks.forEach(link => {

    link.addEventListener("click", () => {

        setActiveSidebarLink(link);

    });

});


/* Automatically Highlight Visible Section */

const pageSections = document.querySelectorAll(
    "#home, #workspace, #how-it-works, #about"
);

if ("IntersectionObserver" in window && pageSections.length > 0) {

    const sectionObserver = new IntersectionObserver(entries => {

        entries.forEach(entry => {

            if (!entry.isIntersecting) return;

            const sectionId = entry.target.id;

            const matchingLink = document.querySelector(
                `.sidebar-link[href="#${sectionId}"]`
            );

            if (matchingLink) {
                setActiveSidebarLink(matchingLink);
            }

        });

    }, {
        root: null,
        threshold: 0.35
    });

    pageSections.forEach(section => {
        sectionObserver.observe(section);
    });

}


/* =========================================
   MOBILE MENU
========================================= */

if (mobileMenu && navLinks) {

    mobileMenu.addEventListener("click", () => {

        navLinks.classList.toggle("active");

    });

    document.querySelectorAll(".nav-links a").forEach(link => {

        link.addEventListener("click", () => {
            navLinks.classList.remove("active");
        });

    });

}


/* =========================================
   CHARACTER COUNTER
========================================= */

function updateCounter() {

    if (!inputText || !charCount) return;

    const count = inputText.value.length;

    charCount.textContent = `${count} / 5000`;

}


/* Input Changes */

if (inputText) {

    inputText.addEventListener("input", () => {

        updateCounter();
        hideMessage();

    });

}


/* =========================================
   CLEAR RESULT
========================================= */

function clearResult() {

    const cc = document.getElementById("compareCard");
    if (cc) cc.hidden = true;

    if (resultText) {

        resultText.textContent = "";
        resultText.hidden = true;

    }

    if (emptyState) {
        emptyState.hidden = false;
    }

    if (copyBtn) {
        copyBtn.disabled = true;
    }

}


/* =========================================
   MESSAGE SYSTEM
========================================= */

function showMessage(message, type = "warning") {

    if (!messageBox) return;

    messageBox.textContent = message;
    messageBox.hidden = false;

    if (type === "success") {

        messageBox.style.background = "#eaf9f2";
        messageBox.style.borderColor = "#c7efdf";
        messageBox.style.color = "#23845f";

    } else {

        messageBox.style.background = "#fff6e9";
        messageBox.style.borderColor = "#ffe3bd";
        messageBox.style.color = "#a36a20";

    }

}


function hideMessage() {

    if (messageBox) {
        messageBox.hidden = true;
    }

}


/* =========================================
   CLEAR INPUT
========================================= */

if (clearBtn) {

    clearBtn.addEventListener("click", () => {

        if (inputText) {
            inputText.value = "";
        }

        updateCounter();
        clearResult();
        hideMessage();

        showMessage(
            translations[currentLanguage].clearMessage,
            "success"
        );

    });

}


/* =========================================
   SAMPLE TEXT
========================================= */

if (sampleBtn) {

    sampleBtn.addEventListener("click", () => {

        if (!inputText) return;

        inputText.value = translations[currentLanguage].sampleText;

        updateCounter();
        clearResult();
        hideMessage();

        inputText.focus();

    });

}


/* =========================================
   SIMPLIFY BUTTON  (real backend call: POST /api/simplify)
========================================= */

/* Same-origin by default (backend serves this UI). Override with window.API_BASE for a separate dev server. */
const API_BASE = window.API_BASE || "";

Object.assign(translations.en, {
    cmpTitle: "Original vs. Simplified",
    simplifying: "Simplifying...",
    serverError: "Could not reach the server. Make sure the backend is running.",
    readingEase: "Reading ease",
    words: "words",
    avgSentence: "avg sentence",
    modelLabel: "Model"
});
Object.assign(translations.ar, {
    cmpTitle: "النص الأصلي مقابل المبسط",
    simplifying: "جارٍ التبسيط...",
    serverError: "تعذر الاتصال بالخادم. تأكد من تشغيل الـ Backend.",
    readingEase: "سهولة القراءة",
    words: "كلمة",
    avgSentence: "متوسط الجملة",
    modelLabel: "النموذج"
});

const compareCard = document.getElementById("compareCard");
let isSimplifying = false;

function statsLine(r) {
    const t = translations[currentLanguage];
    return `${t.readingEase}: ${r.flesch_reading_ease} (${r.level}) · ${r.words} ${t.words} · ${t.avgSentence}: ${r.avg_sentence_length}`;
}

function renderResult(data) {
    resultText.textContent = data.simplified;
    resultText.hidden = false;
    emptyState.hidden = true;
    copyBtn.disabled = false;

    document.getElementById("cmpOriginal").textContent = data.original;
    document.getElementById("cmpSimplified").textContent = data.simplified;
    document.getElementById("cmpOriginalStats").textContent = statsLine(data.original_readability);
    document.getElementById("cmpSimplifiedStats").textContent = statsLine(data.simplified_readability);
    document.getElementById("cmpMeta").textContent =
        `${translations[currentLanguage].modelLabel}: ${data.model} · ${data.latency_ms} ms`;
    compareCard.hidden = false;
}

function setLoading(on) {
    isSimplifying = on;
    simplifyBtn.disabled = on;
    simplifyBtn.style.opacity = on ? "0.7" : "";
    simplifyBtn.querySelector("[data-i18n='simplifyBtn']").textContent =
        translations[currentLanguage][on ? "simplifying" : "simplifyBtn"];
    if (on) {
        emptyState.hidden = true;
        resultText.hidden = false;
        resultText.innerHTML = '<span class="loading-dots" aria-label="loading"><i></i><i></i><i></i></span>';
        compareCard.hidden = true;
    }
}

if (simplifyBtn) {
    simplifyBtn.addEventListener("click", async () => {
        if (!inputText || isSimplifying) return;

        const text = inputText.value.trim();
        if (!text) {
            showMessage(translations[currentLanguage].emptyInput);
            inputText.focus();
            return;
        }

        hideMessage();
        setLoading(true);

        try {
            const res = await fetch(`${API_BASE}/api/simplify`, {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ text })
            });
            const data = await res.json().catch(() => ({}));
            if (!res.ok) throw new Error(data.detail || `HTTP ${res.status}`);
            renderResult(data);
        } catch (err) {
            clearResult();
            const network = err instanceof TypeError;
            showMessage(network ? translations[currentLanguage].serverError : err.message);
        } finally {
            setLoading(false);
        }
    });
}


/* =========================================
   COPY RESULT
========================================= */

if (copyBtn) {

    copyBtn.addEventListener("click", async () => {

        if (!resultText) return;

        const text = resultText.textContent.trim();

        if (!text) return;

        try {

            await navigator.clipboard.writeText(text);

            showMessage(
                translations[currentLanguage].copied,
                "success"
            );

        } catch (error) {

            showMessage(
                translations[currentLanguage].copyFailed
            );

        }

    });

}


/* =========================================
   INITIALIZATION
========================================= */

updateLanguage("en");

updateCounter();

clearResult();
