/**
 * LearnHub Interactive Learning Platform JavaScript
 * - Client-side Markdown parser for lesson notes, quiz questions & explanations
 * - Code syntax highlighting and Copy-to-Clipboard
 * - Interactive Quiz choice selection and validation
 * - In-browser and API Code Execution Runner
 * - Code Playground presets & tab-key indentation
 */

document.addEventListener("DOMContentLoaded", () => {
  initMobileNav();
  initMarkdownElements();
  initQuizInteractions();
  initLessonCodeRunner();
  initPlayground();
  initTabIndentation();
  initFlashAutoDismiss();
});

function initMobileNav() {
  const toggle = document.getElementById("nav-toggle");
  const nav = document.getElementById("main-nav");
  if (!toggle || !nav) return;

  toggle.addEventListener("click", () => {
    const isOpen = nav.classList.toggle("open");
    toggle.classList.toggle("active", isOpen);
    toggle.setAttribute("aria-expanded", String(isOpen));
  });

  window.addEventListener("resize", () => {
    if (window.innerWidth > 768 && nav.classList.contains("open")) {
      nav.classList.remove("open");
      toggle.classList.remove("active");
      toggle.setAttribute("aria-expanded", "false");
    }
  });
}

// -------------------------------------------------------------
// 1. MARKDOWN & CODE PARSING (LESSONS, QUIZZES & EXPLANATIONS)
// -------------------------------------------------------------
function initMarkdownElements() {
  const markdownContainers = document.querySelectorAll("#lesson-content, .markdown-content");
  if (!markdownContainers.length) return;

  markdownContainers.forEach((container) => {
    const rawMarkdown = container.textContent || "";
    if (!rawMarkdown.trim()) return;

    const html = parseMarkdown(rawMarkdown);
    container.innerHTML = html;

    // Enhance all code blocks with copy buttons and runner triggers
    const preBlocks = container.querySelectorAll("pre");
    preBlocks.forEach((pre) => {
      const codeEl = pre.querySelector("code");
      if (!codeEl) return;

      // Wrap pre in code-block-wrapper
      const wrapper = document.createElement("div");
      wrapper.className = "code-block-wrapper";
      pre.parentNode.insertBefore(wrapper, pre);
      wrapper.appendChild(pre);

      // Code header bar
      const bar = document.createElement("div");
      bar.className = "code-toolbar-bar";

      // Detect language class
      const langClass = Array.from(codeEl.classList).find(c => c.startsWith("language-"));
      const lang = langClass ? langClass.replace("language-", "").toUpperCase() : "CODE";

      const langBadge = document.createElement("span");
      langBadge.className = "code-lang-badge";
      langBadge.textContent = lang;
      bar.appendChild(langBadge);

      const btnGroup = document.createElement("div");
      btnGroup.className = "code-btn-group";

      // "Run Example" button if Python or JS and runner exists on page
      const liveInput = document.getElementById("live-code-input");
      if ((lang === "PYTHON" || lang === "JAVASCRIPT") && liveInput) {
        const runBtn = document.createElement("button");
        runBtn.type = "button";
        runBtn.className = "code-tool-btn run-sample-btn";
        runBtn.innerHTML = "⚡ Run Example";
        runBtn.addEventListener("click", () => {
          liveInput.value = codeEl.textContent.trim();
          liveInput.scrollIntoView({ behavior: "smooth" });
          const runnerBtn = document.getElementById("btn-run-code");
          if (runnerBtn) runnerBtn.click();
        });
        btnGroup.appendChild(runBtn);
      }

      // "Copy" button
      const copyBtn = document.createElement("button");
      copyBtn.type = "button";
      copyBtn.className = "code-tool-btn copy-code-btn";
      copyBtn.innerHTML = "📋 Copy";
      copyBtn.addEventListener("click", () => {
        navigator.clipboard.writeText(codeEl.textContent).then(() => {
          copyBtn.innerHTML = "✓ Copied!";
          setTimeout(() => { copyBtn.innerHTML = "📋 Copy"; }, 2000);
        });
      });
      btnGroup.appendChild(copyBtn);

      bar.appendChild(btnGroup);
      wrapper.insertBefore(bar, pre);
    });

    // Re-run Prism highlighting under this container
    if (window.Prism) {
      window.Prism.highlightAllUnder(container);
    }
  });
}

// Lightweight Markdown to HTML parser
function parseMarkdown(md) {
  let lines = md.replace(/\r\n/g, "\n").split("\n");
  let inCode = false;
  let codeLang = "";
  let codeBuffer = [];
  let html = [];

  for (let i = 0; i < lines.length; i++) {
    let line = lines[i];

    // Fenced Code Block: ```python
    if (line.trim().startsWith("```")) {
      if (!inCode) {
        inCode = true;
        codeLang = line.trim().slice(3).trim() || "plaintext";
        codeBuffer = [];
      } else {
        inCode = false;
        const escaped = escapeHtml(codeBuffer.join("\n"));
        html.push(`<pre><code class="language-${codeLang}">${escaped}</code></pre>`);
      }
      continue;
    }

    if (inCode) {
      codeBuffer.push(line);
      continue;
    }

    // Horizontal Rule
    if (/^---+$|^\*\*\*+$/.test(line.trim())) {
      html.push("<hr />");
      continue;
    }

    // Headings
    if (line.startsWith("### ")) {
      html.push(`<h3>${formatInline(line.slice(4))}</h3>`);
      continue;
    }
    if (line.startsWith("## ")) {
      html.push(`<h2>${formatInline(line.slice(3))}</h2>`);
      continue;
    }
    if (line.startsWith("# ")) {
      html.push(`<h1>${formatInline(line.slice(2))}</h1>`);
      continue;
    }

    // Bullet points
    if (line.trim().startsWith("- ") || line.trim().startsWith("* ")) {
      html.push(`<li>${formatInline(line.trim().slice(2))}</li>`);
      continue;
    }

    // Empty lines
    if (line.trim() === "") {
      html.push("<br />");
      continue;
    }

    // Paragraph
    html.push(`<p>${formatInline(line)}</p>`);
  }

  return html.join("\n");
}

function formatInline(str) {
  return str
    .replace(/\*\*(.*?)\*\*/g, "<strong>$1</strong>")
    .replace(/\*(.*?)\*/g, "<em>$1</em>")
    .replace(/`([^`]+)`/g, '<code class="inline-code">$1</code>')
    .replace(/\[(.*?)\]\((.*?)\)/g, '<a href="$2" target="_blank" rel="noopener">$1</a>');
}

function escapeHtml(text) {
  return text
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;");
}

// -------------------------------------------------------------
// 2. QUIZ CHOICE SELECTION & INTERACTION
// -------------------------------------------------------------
function initQuizInteractions() {
  const choiceCards = document.querySelectorAll(".choice-card");
  if (!choiceCards.length) return;

  choiceCards.forEach((card) => {
    const radio = card.querySelector("input[type='radio']");
    if (!radio) return;

    if (radio.checked) {
      card.classList.add("selected-choice");
    }

    card.addEventListener("click", () => {
      choiceCards.forEach(c => c.classList.remove("selected-choice"));
      radio.checked = true;
      card.classList.add("selected-choice");
    });

    radio.addEventListener("change", () => {
      choiceCards.forEach(c => c.classList.remove("selected-choice"));
      if (radio.checked) {
        card.classList.add("selected-choice");
      }
    });
  });

  const quizForm = document.getElementById("quiz-submission-form");
  if (quizForm) {
    quizForm.addEventListener("submit", (e) => {
      const selected = quizForm.querySelector("input[name='answer']:checked");
      if (!selected) {
        e.preventDefault();
        alert("Please choose an answer before submitting.");
      }
    });
  }
}

// -------------------------------------------------------------
// 3. LESSON INLINE CODE RUNNER WIDGET
// -------------------------------------------------------------
function initLessonCodeRunner() {
  const runBtn = document.getElementById("btn-run-code");
  const loadExBtn = document.getElementById("btn-load-example");
  const codeInput = document.getElementById("live-code-input");
  const consoleOutput = document.getElementById("code-output");
  const clearBtn = document.getElementById("btn-clear-console");

  if (!runBtn || !codeInput || !consoleOutput) return;

  if (clearBtn) {
    clearBtn.addEventListener("click", () => {
      consoleOutput.textContent = "Console cleared.";
    });
  }

  // Load first code snippet from lesson if available
  if (loadExBtn) {
    loadExBtn.addEventListener("click", () => {
      const firstCode = document.querySelector("#lesson-content code.language-python") ||
                        document.querySelector("#lesson-content code");
      if (firstCode) {
        codeInput.value = firstCode.textContent.trim();
        consoleOutput.textContent = "Loaded code example from lesson. Ready to run!";
      } else {
        alert("No code snippet found in this lesson.");
      }
    });
  }

  runBtn.addEventListener("click", async () => {
    const code = codeInput.value.trim();
    if (!code) {
      consoleOutput.textContent = "Please enter some code to run.";
      return;
    }

    runBtn.disabled = true;
    runBtn.textContent = "⏳ Running...";
    consoleOutput.textContent = "Executing code...";

    try {
      const response = await fetch("/api/run-code", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ code: code })
      });
      const data = await response.json();
      consoleOutput.textContent = data.output || "(No output returned)";
    } catch (err) {
      consoleOutput.textContent = `Network / Execution Error: ${err.message}`;
    } finally {
      runBtn.disabled = false;
      runBtn.textContent = "▶ Run Code";
    }
  });
}

// -------------------------------------------------------------
// 4. FULL PLAYGROUND PAGE
// -------------------------------------------------------------
function initPlayground() {
  const pgRunBtn = document.getElementById("pg-run-btn");
  const pgCode = document.getElementById("pg-code");
  const pgOutput = document.getElementById("pg-output");
  const pgClearBtn = document.getElementById("pg-clear-btn");
  const langSelect = document.getElementById("playground-lang");
  const presetSelect = document.getElementById("preset-selector");
  const copyBtn = document.getElementById("btn-copy-code");
  const editorTitle = document.getElementById("editor-title");

  if (!pgRunBtn || !pgCode || !pgOutput) return;

  const presets = {
    py_basics: `# Python Variables, Collections, and Functions
student = "Alex Rivera"
scores = [88, 92, 79, 95, 84]

avg_score = sum(scores) / len(scores)
highest = max(scores)

print(f"Student: {student}")
print(f"Scores: {scores}")
print(f"Average: {avg_score:.2f}")
print(f"Highest Score: {highest}")

# List comprehension: filter scores >= 85
honors = [s for s in scores if s >= 85]
print("Honors Scores (>=85):", honors)
`,
    py_oop: `# Object-Oriented Programming (OOP) in Python
class Course:
    def __init__(self, title, category, level):
        self.title = title
        self.category = category
        self.level = level
        self.enrolled = []

    def enroll(self, student):
        self.enrolled.append(student)
        print(f"Enrolled {student} into {self.title}!")

    def summary(self):
        return f"{self.title} ({self.category} - {self.level}): {len(self.enrolled)} students"

c = Course("Python Masterclass", "Programming", "Beginner")
c.enroll("Siva Prasath")
c.enroll("Alice Smith")
print(c.summary())
`,
    py_algo: `# Two-Sum Algorithm (Sorted Two-Pointer Approach)
def two_sum(numbers, target):
    left, right = 0, len(numbers) - 1
    while left < right:
        curr = numbers[left] + numbers[right]
        if curr == target:
            return (left, right)
        elif curr < target:
            left += 1
        else:
            right -= 1
    return None

data = [2, 5, 8, 11, 15, 20, 24]
target_val = 19
result = two_sum(data, target_val)
print(f"Array: {data}")
print(f"Target sum: {target_val}")
if result:
    i, j = result
    print(f"Found at indices [{i}, {j}]: {data[i]} + {data[j]} = {target_val}")
`,
    js_fetch: `// Modern Asynchronous JavaScript: Mock Data Fetch
async function simulateFetchUserData(userId) {
  console.log("Connecting to API endpoint...");
  
  // Simulate network delay
  await new Promise(resolve => setTimeout(resolve, 600));

  const mockDb = {
    101: { name: "Siva Prasath", track: "Python & Web", coursesCompleted: 4 },
    102: { name: "Sarah Jenkins", track: "Data Science", coursesCompleted: 6 }
  };

  const user = mockDb[userId];
  if (!user) throw new Error("User ID not found in database.");
  
  return user;
}

simulateFetchUserData(101)
  .then(data => console.log("User Loaded Successfully:", JSON.stringify(data, null, 2)))
  .catch(err => console.error("Error:", err.message));
`,
    js_dom: `// JavaScript Array Methods & Computations
const students = [
  { name: "Siva", score: 94, category: "Python" },
  { name: "Maya", score: 88, category: "Data Science" },
  { name: "Leo", score: 76, category: "Web Dev" },
  { name: "Elena", score: 98, category: "Python" }
];

// Map, Filter, Reduce
const pythonStudents = students.filter(s => s.category === "Python");
console.log("Python students:", pythonStudents.map(s => s.name));

const averageScore = students.reduce((acc, s) => acc + s.score, 0) / students.length;
console.log("Class Average:", averageScore.toFixed(1));
`
  };

  if (presetSelect) {
    presetSelect.addEventListener("change", () => {
      const val = presetSelect.value;
      if (presets[val]) {
        pgCode.value = presets[val];
        if (val.startsWith("py_")) {
          langSelect.value = "python";
          editorTitle.textContent = "main.py";
        } else {
          langSelect.value = "javascript";
          editorTitle.textContent = "script.js";
        }
      }
    });
  }

  if (langSelect) {
    langSelect.addEventListener("change", () => {
      editorTitle.textContent = langSelect.value === "python" ? "main.py" : "script.js";
    });
  }

  if (pgClearBtn) {
    pgClearBtn.addEventListener("click", () => {
      pgOutput.textContent = "Output cleared.";
    });
  }

  if (copyBtn) {
    copyBtn.addEventListener("click", () => {
      navigator.clipboard.writeText(pgCode.value).then(() => {
        copyBtn.textContent = "✓ Copied!";
        setTimeout(() => { copyBtn.textContent = "Copy Code"; }, 2000);
      });
    });
  }

  pgRunBtn.addEventListener("click", async () => {
    const code = pgCode.value.trim();
    if (!code) {
      pgOutput.textContent = "Please enter code to run.";
      return;
    }

    const currentLang = langSelect ? langSelect.value : "python";

    if (currentLang === "javascript") {
      executeJavaScript(code, pgOutput);
      return;
    }

    // Python API Runner
    pgRunBtn.disabled = true;
    pgRunBtn.textContent = "⏳ Running...";
    pgOutput.textContent = "Executing Python script on backend...";

    try {
      const response = await fetch("/api/run-code", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ code: code })
      });
      const data = await response.json();
      pgOutput.textContent = data.output || "(Code executed with no output)";
    } catch (err) {
      pgOutput.textContent = `Execution Error: ${err.message}`;
    } finally {
      pgRunBtn.disabled = false;
      pgRunBtn.textContent = "▶ Run Code";
    }
  });
}

function executeJavaScript(code, outputEl) {
  outputEl.textContent = "Running JavaScript in browser environment...\n\n";
  const logs = [];
  const originalLog = console.log;
  const originalError = console.error;
  const originalWarn = console.warn;

  console.log = (...args) => {
    logs.push(args.map(a => typeof a === "object" ? JSON.stringify(a, null, 2) : String(a)).join(" "));
  };
  console.error = (...args) => {
    logs.push("[ERROR] " + args.join(" "));
  };
  console.warn = (...args) => {
    logs.push("[WARN] " + args.join(" "));
  };

  try {
    const fn = new Function(code);
    const returnVal = fn();
    if (returnVal !== undefined) {
      logs.push(`Returned: ${JSON.stringify(returnVal)}`);
    }
  } catch (err) {
    logs.push(`JavaScript Runtime Error: ${err.message}`);
  } finally {
    console.log = originalLog;
    console.error = originalError;
    console.warn = originalWarn;
    outputEl.textContent = logs.length > 0 ? logs.join("\n") : "(Code executed successfully with no logs)";
  }
}

// -------------------------------------------------------------
// 5. TAB KEY INDENTATION IN TEXTAREAS
// -------------------------------------------------------------
function initTabIndentation() {
  const textareas = document.querySelectorAll("textarea.code-editor, #live-code-input");
  textareas.forEach(ta => {
    ta.addEventListener("keydown", (e) => {
      if (e.key === "Tab") {
        e.preventDefault();
        const start = ta.selectionStart;
        const end = ta.selectionEnd;
        ta.value = ta.value.substring(0, start) + "    " + ta.value.substring(end);
        ta.selectionStart = ta.selectionEnd = start + 4;
      }
    });
  });
}

// -------------------------------------------------------------
// 6. FLASH MESSAGE AUTO-DISMISS
// -------------------------------------------------------------
function initFlashAutoDismiss() {
  const flashes = document.querySelectorAll(".flash");
  flashes.forEach(f => {
    setTimeout(() => {
      f.style.transition = "opacity 0.6s ease, transform 0.6s ease";
      f.style.opacity = "0";
      f.style.transform = "translateY(-10px)";
      setTimeout(() => f.remove(), 600);
    }, 6000);
  });
}
