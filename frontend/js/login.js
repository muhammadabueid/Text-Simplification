/* =========================================
   SIMPLETEXT - LOGIN UI
   Front-end demonstration only
========================================= */

(() => {
    const loginScreen = document.getElementById("loginScreen");
    const siteContent = document.getElementById("siteContent");
    const authForm = document.getElementById("authForm");
    const authEmail = document.getElementById("authEmail");
    const authPassword = document.getElementById("authPassword");
    const authName = document.getElementById("authName");
    const nameField = document.getElementById("nameField");
    const loginTab = document.getElementById("loginTab");
    const signupTab = document.getElementById("signupTab");
    const authTitle = document.getElementById("authTitle");
    const authSubtitle = document.getElementById("authSubtitle");
    const authSubmitText = document.getElementById("authSubmitText");
    const authFeedback = document.getElementById("authFeedback");
    const togglePassword = document.getElementById("togglePassword");
    const authLanguageBtn = document.getElementById("authLanguageBtn");
    const authLanguageLabel = document.getElementById("authLanguageLabel");
    const forgotPassword = document.getElementById("forgotPassword");

    if (!loginScreen || !siteContent || !authForm) return;

    let authMode = "login";
    let authLanguage = "en";

    const words = {
        en: {
            loginTitle: "Welcome back",
            loginSubtitle: "Sign in to continue to your workspace.",
            signupTitle: "Create your account",
            signupSubtitle: "Join SimpleText and make reading easier.",
            login: "Sign In",
            signup: "Create Account",
            name: "Your name",
            show: "Show password",
            hide: "Hide password",
            requiredName: "Please enter your name.",
            invalid: "Please enter a valid email and a password of at least 6 characters.",
            demo: "This is a front-end demo. Authentication will be connected to the project backend later.",
            forgot: "Password recovery will be available after backend integration.",
            arabic: "العربية",
            english: "English"
        },
        ar: {
            loginTitle: "مرحبًا بعودتك",
            loginSubtitle: "سجّل الدخول للانتقال إلى مساحة العمل.",
            signupTitle: "أنشئ حسابك",
            signupSubtitle: "انضم إلى SimpleText واجعل القراءة أسهل.",
            login: "تسجيل الدخول",
            signup: "إنشاء حساب",
            name: "اكتب اسمك",
            show: "إظهار كلمة المرور",
            hide: "إخفاء كلمة المرور",
            requiredName: "من فضلك اكتب اسمك.",
            invalid: "أدخل بريدًا إلكترونيًا صحيحًا وكلمة مرور لا تقل عن 6 أحرف.",
            demo: "هذه نسخة تجريبية للواجهة. سيتم ربط تسجيل الحسابات بالـ Backend لاحقًا.",
            forgot: "استعادة كلمة المرور ستكون متاحة بعد ربط الـ Backend.",
            arabic: "العربية",
            english: "English"
        }
    };

    function setAuthLanguage(language) {
        authLanguage = language;

        const isArabic = language === "ar";

        document.documentElement.lang = language;
        document.documentElement.dir = isArabic ? "rtl" : "ltr";

        document.querySelectorAll("[data-auth-en]").forEach(element => {
            element.textContent = element.dataset[
                isArabic ? "authAr" : "authEn"
            ];
        });

        document.querySelectorAll("[data-auth-placeholder-en]").forEach(element => {
            element.placeholder = element.dataset[
                isArabic ? "authPlaceholderAr" : "authPlaceholderEn"
            ];
        });

        authLanguageLabel.textContent = isArabic
            ? words.ar.english
            : words.en.arabic;

        updateAuthMode();

        togglePassword.setAttribute(
            "aria-label",
            authPassword.type === "password"
                ? words[language].show
                : words[language].hide
        );
    }

    function updateAuthMode() {
        const isSignup = authMode === "signup";
        const t = words[authLanguage];

        nameField.hidden = !isSignup;

        document.getElementById("rememberRow").hidden = isSignup;
        document.getElementById("forgotPassword").hidden = isSignup;

        authName.required = isSignup;

        authPassword.autocomplete = isSignup
            ? "new-password"
            : "current-password";

        loginTab.classList.toggle("active", !isSignup);
        signupTab.classList.toggle("active", isSignup);

        loginTab.setAttribute("aria-selected", String(!isSignup));
        signupTab.setAttribute("aria-selected", String(isSignup));

        authTitle.textContent = isSignup
            ? t.signupTitle
            : t.loginTitle;

        authSubtitle.textContent = isSignup
            ? t.signupSubtitle
            : t.loginSubtitle;

        authSubmitText.textContent = isSignup
            ? t.signup
            : t.login;

        authFeedback.hidden = true;
    }

    function showFeedback(message) {
        authFeedback.textContent = message;
        authFeedback.hidden = false;
    }

    function enterDashboard() {
        loginScreen.hidden = true;
        siteContent.hidden = false;

        window.scrollTo({
            top: 0,
            behavior: "instant"
        });
    }

    loginTab.addEventListener("click", () => {
        authMode = "login";
        updateAuthMode();
    });

    signupTab.addEventListener("click", () => {
        authMode = "signup";
        updateAuthMode();
    });

    authLanguageBtn.addEventListener("click", () => {
        setAuthLanguage(authLanguage === "en" ? "ar" : "en");
    });

    togglePassword.addEventListener("click", () => {
        const showing = authPassword.type === "password";

        authPassword.type = showing ? "text" : "password";

        togglePassword.setAttribute(
            "aria-label",
            showing
                ? words[authLanguage].hide
                : words[authLanguage].show
        );
    });

    forgotPassword.addEventListener("click", () => {
        showFeedback(words[authLanguage].forgot);
    });

    authForm.addEventListener("submit", event => {
        event.preventDefault();

        if (authMode === "signup" && !authName.value.trim()) {
            showFeedback(words[authLanguage].requiredName);
            authName.focus();
            return;
        }

        if (
            !authEmail.checkValidity() ||
            authPassword.value.length < 6
        ) {
            showFeedback(words[authLanguage].invalid);
            return;
        }

        // Demo navigation only. No account or password is stored.
        showFeedback(words[authLanguage].demo);

        window.setTimeout(enterDashboard, 650);
    });

    setAuthLanguage("en");
})();