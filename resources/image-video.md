# Image & Video OSINT

[Back to the index](../README.md)

Find earlier publications, compare visual evidence and inspect media metadata. Start with non-sensitive images and preserve the original file. Do not use this workflow to identify or track private individuals.

**Effectiveness guide:** High = particularly useful for the stated task when adequate data exists; Medium = useful for leads or corroboration. These are qualitative editorial assessments, not measured accuracy, test results or guarantees. Service availability, access and features may change.

## Tools (34)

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

## Additional resources from the bookmark collection

### [DupliChecker](https://duplichecker.com/reverse-image-search.php)

Reverse image search.

(*How to use:* Compare matches for a public image against another engine. *Effectiveness:* Medium: coverage depends on upstream indexes.)

### [Berify](https://berify.com)

Reverse image and video search.

(*How to use:* Search an image you own or public media for reused copies. *Effectiveness:* Medium: coverage and access tiers vary.)

### [Photo Sherlock](https://photosherlock.com)

Reverse image search application.

(*How to use:* Compare public image matches across available engines. *Effectiveness:* Medium: results need independent confirmation.)

### [SmallSEOTools](https://smallseotools.com/reverse-image-search)

Reverse image search aggregator.

(*How to use:* Search a non-sensitive image and open the actual matching pages. *Effectiveness:* Medium: not an independent image index.)

### [Image Search](https://image-search.org)

Image similarity search.

(*How to use:* Use a public non-personal image to discover similar publications. *Effectiveness:* Medium: similarity does not prove common origin.)

### [ReverseImageSearch](https://reverseimagesearch.com)

Image search interface.

(*How to use:* Cross-check a public image with other search engines. *Effectiveness:* Medium: dependent on third-party coverage.)

### [Shutterstock](https://shutterstock.com)

Stock photo and video library.

(*How to use:* Search visible objects or descriptive keywords to check possible stock imagery. *Effectiveness:* High for matching known stock assets; licenses still apply.)

### [Jeffrey's Image Metadata Viewer](https://exif.regex.info/exif.cgi)

Image metadata viewer.

(*How to use:* Inspect a non-sensitive copy for retained EXIF and IPTC fields. *Effectiveness:* High for intact metadata; fields can be fabricated.)

### [Metapicz](https://metapicz.com)

Image metadata extraction.

(*How to use:* Submit a non-sensitive image and review available technical fields. *Effectiveness:* High when metadata survives; availability unverified.)

### [MEVER Forensics](https://mever.iti.gr/forensics)

Research-oriented multimedia forensics.

(*How to use:* Compare available forensic outputs on authorized media copies. *Effectiveness:* Medium: forensic indicators are not proof of manipulation.)

### [Camera Ballistics](https://mobiledit.com/camera-ballistics)

Camera-source forensic software.

(*How to use:* Examine authorized image evidence using the documented desktop workflow. *Effectiveness:* Medium to high with suitable originals and reference data.)

### [Focus Magic](https://focusmagic.com)

Image sharpening and deblurring.

(*How to use:* Create a separate enhanced copy and compare it with the original. *Effectiveness:* Medium: processing cannot restore genuinely missing evidence.)

### [Icons8 Upscaler](https://icons8.com/upscaler)

Image enlargement.

(*How to use:* Upscale a non-sensitive image for visual inspection, marking the result as processed. *Effectiveness:* Low as evidence: new detail may be synthetic.)

### [Upscayl](https://upscayl.org)

Local AI image upscaling.

(*How to use:* Process a copy offline and retain the original alongside the result. *Effectiveness:* Low as evidence: generated details are not observations.)

### [Remini](https://remini.ai)

AI image enhancement.

(*How to use:* Use only a non-sensitive image and label the output as an enhancement. *Effectiveness:* Low as evidence: invented details can mislead.)

### [Merlin Bird ID](https://merlin.allaboutbirds.org)

Bird species identification.

(*How to use:* Compare a public wildlife image with reference descriptions and species ranges. *Effectiveness:* Medium for ecological context; no location proof.)

### [Deepware Scanner](https://scanner.deepware.ai)

Deepfake screening.

(*How to use:* Screen authorized public video and corroborate any alerts with source verification. *Effectiveness:* Low to medium: detector scores have false positives and negatives.)

### [AI or Not](https://aiornot.com)

AI-generated media screening.

(*How to use:* Use an authorized public sample and treat the result as a lead only. *Effectiveness:* Low: classification cannot establish provenance.)

### [Illuminarty](https://illuminarty.ai/en)

AI-image detection.

(*How to use:* Compare an authorized image with other forensic observations. *Effectiveness:* Low: detector results are not conclusive.)

### [Hive AI detection](https://hivemoderation.com/ai-generated-content-detection)

Synthetic content screening.

(*How to use:* Review documented detection features and validate against known examples. *Effectiveness:* Low to medium: predictions vary by media and model.)

### [ElevenLabs Speech Classifier](https://elevenlabs.io/ai-speech-classifier)

Synthetic speech screening.

(*How to use:* Check a non-sensitive audio clip for supported synthetic speech indicators. *Effectiveness:* Low: does not detect every generator or prove speaker identity.)

### [AI Voice Detector](https://aivoicedetector.com)

Voice authenticity screening.

(*How to use:* Analyze authorized audio only and compare source provenance. *Effectiveness:* Low: independent verification is essential.)
