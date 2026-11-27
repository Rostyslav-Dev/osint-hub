# Image & Video OSINT

[Back to the index](../README.md)

Find earlier publications, compare visual evidence and inspect media metadata. Start with non-sensitive images and preserve the original file. Do not use this workflow to identify or track private individuals.

**Effectiveness guide:** High = particularly useful for the stated task when adequate data exists; Medium = useful for leads or corroboration. These are qualitative editorial assessments, not measured accuracy, test results or guarantees. Service availability, access and features may change.

## Tools (12)

### [TinEye](https://tineye.com/)

Reverse image search for copies of an image.

(*How to use:* Upload a public image or paste its URL; sort matches by oldest and inspect the source pages. *Effectiveness:* High for exact and modified copies; coverage varies, and the oldest indexed result is not necessarily the original.)

### [Google Images](https://www.google.com/imghp)

Visual search for objects, landmarks and related publications.

(*How to use:* Use the camera/Lens control with a non-sensitive image; crop to a distinctive object and compare results. *Effectiveness:* High for common objects and widely published images; visually similar results do not prove a match.)

### [Bing Visual Search](https://www.bing.com/visualsearch)

An independent visual-search index.

(*How to use:* Upload a non-sensitive image and compare matches with another reverse-search engine. *Effectiveness:* Medium to high for complementary visual matches; index coverage and ranking vary.)

### [Forensically](https://29a.ch/photo-forensics/)

Inspect possible editing artifacts, noise, clones and compression patterns.

(*How to use:* Open a copy of the image; compare clone detection and error-level analysis with the original context. *Effectiveness:* Medium for finding anomalies; compression and ordinary editing can create false positives.)

### [InVID-WeVerify](https://www.invid-project.eu/tools-and-services/invid-verification-plugin/)

Video verification and keyframe extraction.

(*How to use:* Use its verification extension to extract keyframes from a public video; reverse-search several distinct frames. *Effectiveness:* High for reused footage; requires corroboration of time, place and original source.)

### [Metadata2Go](https://www.metadata2go.com/)

Online inspection of file metadata.

(*How to use:* Upload only a non-sensitive copy of a file you are authorized to analyze; inspect available EXIF fields. *Effectiveness:* High when metadata survives; no reliable results when platforms strip metadata. Avoid uploading confidential files.)

### [The eXif.er](https://www.thexifer.net/)

Inspect embedded image metadata in a browser.

(*How to use:* Use a non-sensitive copy and inspect available camera and date fields without changing the evidence. *Effectiveness:* Medium to high for intact metadata; fields can be missing or manipulated.)

### [Diffchecker Image Diff](https://www.diffchecker.com/image-diff/)

Compare two image versions.

(*How to use:* Compare aligned, non-sensitive images and inspect highlighted differences. *Effectiveness:* High for visible changes between matched versions; resizing and compression complicate comparisons.)

### [PlantNet](https://identify.plantnet.org/)

Plant identification as an environmental clue.

(*How to use:* Submit a public image of a plant and compare candidate species with independent references. *Effectiveness:* Medium for distinctive plants; predictions are not proof of location.)

### [ExifTool](https://exiftool.org/)

Local, offline metadata extraction (CLI, not a web tool).

(*How to use:* Install from the official project and run `exiftool -a -G1 -s image.jpg` on a working copy. *Effectiveness:* High for reading existing metadata; cannot reconstruct stripped or falsified information.)

### [MediaInfo](https://mediaarea.net/es/MediaInfo)

Inspect video/audio technical metadata (local utility).

(*How to use:* Open a copy of a media file and review container, codec, duration and frame rate. *Effectiveness:* High for technical file properties; does not establish authenticity or capture date.)

### [Sherloq](https://github.com/GuidoBartoli/sherloq)

Local image-forensics toolkit (desktop utility).

(*How to use:* Inspect a working copy using multiple forensic views; record observations and corroborate independently. *Effectiveness:* Medium for exploratory artifact analysis; no single filter proves manipulation.)

## Suggested workflow

1. Preserve the original and calculate a SHA-256 hash.
2. Search the image using TinEye and Google Images; record distinct matching pages.
3. For video, extract several keyframes with InVID.
4. Read metadata locally with ExifTool; inspect potential anomalies with Forensically.
5. Corroborate the earliest publication, caption, date and visible context; report uncertainty.

[Back to the index](../README.md)
