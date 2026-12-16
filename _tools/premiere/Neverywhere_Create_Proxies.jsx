/*
  Neverywhere_Create_Proxies.jsx
  Run from Excalibur (User Command > Execute Script) or File > Scripts in Premiere Pro.

  What it does:
    1. Takes the clips you selected in the Project panel.
    2. Skips anything that already has a proxy, is offline, or has no media file (sequences, titles).
    3. Queues an Apple ProRes 422 Proxy encode for each one in Adobe Media Encoder.
       Files go to a "_Proxies" folder next to the clip's "_Footage" folder
       (for example .../syte_fabiancastro/_Proxies/C8701_Proxy.mov).
       If a clip isn't under a "_Footage" folder, it asks you once where to put them.
    4. When each encode finishes, it attaches the proxy to its clip automatically.

  It does NOT start the Media Encoder queue. Press the green Start button in Media Encoder
  when you're ready (for example after another export has finished).
  Keep Premiere open with the same project until the encodes finish, so the auto-attach can run.
*/

(function () {
    var SCRIPT_NAME = "Neverywhere Create Proxies";

    // Adobe Media Encoder's built-in QuickTime "Apple ProRes 422 Proxy" preset (matches source size).
    var PRESET_CANDIDATES = [
        "/Applications/Adobe Media Encoder 2027/Adobe Media Encoder 2027.app/Contents/MediaIO/systempresets/3F3F3F3F_4D6F6F56/Apple ProRes 422 Proxy.epr",
        "/Applications/Adobe Media Encoder 2026/Adobe Media Encoder 2026.app/Contents/MediaIO/systempresets/3F3F3F3F_4D6F6F56/Apple ProRes 422 Proxy.epr",
        "/Applications/Adobe Media Encoder 2025/Adobe Media Encoder 2025.app/Contents/MediaIO/systempresets/3F3F3F3F_4D6F6F56/Apple ProRes 422 Proxy.epr"
    ];

    function findPreset() {
        for (var i = 0; i < PRESET_CANDIDATES.length; i++) {
            var f = new File(PRESET_CANDIDATES[i]);
            if (f.exists) { return f.fsName; }
        }
        var picked = File.openDialog("Pick a proxy export preset (.epr), e.g. Apple ProRes 422 Proxy", "*.epr");
        return picked ? picked.fsName : null;
    }

    function baseName(path) {
        var name = path.replace(/\\/g, "/").split("/").pop();
        var dot = name.lastIndexOf(".");
        return dot > 0 ? name.substring(0, dot) : name;
    }

    var askedFolder = null;
    function proxyFolderFor(mediaPath) {
        var p = mediaPath.replace(/\\/g, "/");
        var idx = p.indexOf("/_Footage/");
        if (idx >= 0) { return p.substring(0, idx) + "/_Proxies"; }
        if (!askedFolder) {
            var chosen = Folder.selectDialog("Some clips aren't under a _Footage folder. Where should their proxies go?");
            if (!chosen) { return null; }
            askedFolder = chosen.fsName;
        }
        return askedFolder;
    }

    if (!app.project) { alert("Open a project first.", SCRIPT_NAME); return; }

    var selection = app.getCurrentProjectViewSelection();
    if (!selection || selection.length === 0) {
        alert("Select the clips in the Project panel first, then run this again.", SCRIPT_NAME);
        return;
    }

    var presetPath = findPreset();
    if (!presetPath) { alert("No proxy preset chosen, so nothing was queued.", SCRIPT_NAME); return; }

    // Remember which encode job belongs to which clip, across runs.
    if (!$.global.__nwProxyJobs) { $.global.__nwProxyJobs = {}; }
    var jobs = $.global.__nwProxyJobs;

    app.encoder.launchEncoder();

    var queued = [], skipped = [];
    for (var i = 0; i < selection.length; i++) {
        var item = selection[i];
        var label = item.name;
        try {
            if (item.type !== ProjectItemType.CLIP) { skipped.push(label + " (not a clip)"); continue; }
            var mediaPath = item.getMediaPath();
            if (!mediaPath) { skipped.push(label + " (no media file)"); continue; }
            if (item.isOffline && item.isOffline()) { skipped.push(label + " (offline)"); continue; }
            if (item.hasProxy && item.hasProxy()) { skipped.push(label + " (already has a proxy)"); continue; }
            if (item.canProxy && !item.canProxy()) { skipped.push(label + " (Premiere says it can't take a proxy)"); continue; }

            var folderPath = proxyFolderFor(mediaPath);
            if (!folderPath) { skipped.push(label + " (no folder chosen)"); continue; }
            var folder = new Folder(folderPath);
            if (!folder.exists) { folder.create(); }

            var outPath = folderPath + "/" + baseName(mediaPath) + "_Proxy.mov";
            if (new File(outPath).exists) {
                // A proxy file is already there from an earlier run: just attach it.
                item.attachProxy(outPath, 0);
                queued.push(label + " (attached existing file)");
                continue;
            }

            // 0 = encode the entire clip, ignoring In/Out marks. 1 = remove job from queue when done.
            var jobID = app.encoder.encodeProjectItem(item, outPath, presetPath, 0, 1);
            if (jobID) {
                jobs[String(jobID)] = { nodeId: item.nodeId, outPath: outPath };
                queued.push(label);
            } else {
                skipped.push(label + " (Media Encoder didn't accept the job)");
            }
        } catch (e) {
            skipped.push(label + " (error: " + e + ")");
        }
    }

    function findItemByNodeId(root, nodeId) {
        for (var k = 0; k < root.children.numItems; k++) {
            var child = root.children[k];
            if (child.nodeId === nodeId) { return child; }
            if (child.type === ProjectItemType.BIN) {
                var hit = findItemByNodeId(child, nodeId);
                if (hit) { return hit; }
            }
        }
        return null;
    }

    // When Media Encoder finishes a job, attach the new file as that clip's proxy.
    app.encoder.bind("onEncoderJobComplete", function (jobID, outputFilePath) {
        var job = $.global.__nwProxyJobs[String(jobID)];
        if (!job) { return; }
        var clip = findItemByNodeId(app.project.rootItem, job.nodeId);
        if (clip && !clip.hasProxy()) {
            clip.attachProxy(outputFilePath || job.outPath, 0);
        }
        delete $.global.__nwProxyJobs[String(jobID)];
    });

    var msg = "Queued " + queued.length + " proxy encode(s) in Media Encoder.\n" +
              "Press Start in Media Encoder when you're ready. Proxies attach on their own as each one finishes.";
    if (skipped.length) { msg += "\n\nSkipped " + skipped.length + ":\n" + skipped.join("\n"); }
    alert(msg, SCRIPT_NAME);
})();
