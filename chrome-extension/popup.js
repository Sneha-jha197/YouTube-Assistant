
const API_URL = "http://127.0.0.1:8000/api/v1";

const processBtn = document.getElementById("processBtn");
const askBtn = document.getElementById("askBtn");
const questionInput = document.getElementById("question");
const status = document.getElementById("status");
const answer = document.getElementById("answer");
const videoInfo = document.getElementById("videoInfo");

let videoId = null;

function setChatEnabled(enabled) {
    questionInput.disabled = !enabled;
    askBtn.disabled = !enabled;
}

async function initialize() {
    const [tab] = await chrome.tabs.query({
        active: true,
        currentWindow: true
    });

    if (!tab?.url) {
        videoInfo.textContent = "Unable to detect current tab.";
        return;
    }

    try {
        const url = new URL(tab.url);

        if (url.hostname === "youtu.be") {
            videoId = url.pathname.slice(1);
        } else if (
            url.hostname === "youtube.com" ||
            url.hostname.endsWith(".youtube.com")
        ) {
            videoId =
                url.searchParams.get("v") ||
                url.pathname.match(/^\/(?:shorts|live)\/([^/?]+)/)?.[1];
        }

        if (!videoId || !/^[A-Za-z0-9_-]{11}$/.test(videoId)) {
            videoId = null;
            videoInfo.textContent = "Please open a YouTube video first.";
            processBtn.disabled = true;
            return;
        }

        videoInfo.textContent = `Video detected: ${videoId}`;
        processBtn.disabled = false;

        const saved = await chrome.storage.local.get("processedVideoId");

        if (saved.processedVideoId === videoId) {
            status.textContent = "Video already processed.";
            setChatEnabled(true);
        } else {
            setChatEnabled(false);
            status.textContent = "Click Process Video to get started.";
        }

    } catch (error) {
        videoInfo.textContent = "Could not detect the YouTube video.";
    }
}

processBtn.addEventListener("click", async () => {
    processBtn.disabled = true;
    setChatEnabled(false);
    status.textContent = "Processing video... Please wait.";

    try {
        const response = await fetch(`${API_URL}/videos`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                video_id: videoId
            })
        });

        const data = await response.json();

        if (!response.ok || data.status !== "completed") {
            throw new Error(data.detail || "Video processing failed.");
        }

        await chrome.storage.local.set({
            processedVideoId: videoId
        });

        status.textContent = "Video processed successfully!";
        setChatEnabled(true);

    } catch (error) {
        status.textContent = error.message;
        setChatEnabled(false);

    } finally {
        processBtn.disabled = false;
    }
});

askBtn.addEventListener("click", async () => {
    const question = questionInput.value.trim();

    if (!question || !videoId) return;

    askBtn.disabled = true;
    answer.textContent = "Generating answer...";

    try {
        const response = await fetch(`${API_URL}/chat`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                video_id: videoId,
                question: question
            })
        });

        const data = await response.json();

        if (!response.ok) {
            if (response.status === 404) {
                await chrome.storage.local.remove("processedVideoId");
                setChatEnabled(false);
            }

            throw new Error(data.detail || "Failed to generate answer.");
        }

        answer.textContent = data.answer;

    } catch (error) {
        answer.textContent = error.message;

    } finally {
        askBtn.disabled = false;
    }
});

initialize();
