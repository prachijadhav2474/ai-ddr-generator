const fs = require("fs");
const path = require("path");

const {
  Document,
  Packer,
  Paragraph,
  TextRun,
  HeadingLevel,
  Table,
  TableRow,
  TableCell,
  WidthType,
  ImageRun
} = require("docx");

// ---------------- LOAD JSON ----------------
const dataPath = path.join(__dirname, "data", "report.json");

if (!fs.existsSync(dataPath)) {
  console.error("❌ report.json not found in data folder");
  process.exit(1);
}

const report = JSON.parse(fs.readFileSync(dataPath, "utf-8"));

// ---------------- LOAD LOGO ----------------
const logoPath = path.join(__dirname, "assets", "logo.png");

let logo = null;
if (fs.existsSync(logoPath)) {
  logo = fs.readFileSync(logoPath);
}

// ---------------- HELPERS ----------------
const heading = (text) =>
  new Paragraph({
    text,
    heading: HeadingLevel.HEADING_1,
    spacing: { after: 200 }
  });

const subHeading = (text) =>
  new Paragraph({
    text,
    heading: HeadingLevel.HEADING_2,
    spacing: { after: 150 }
  });

const normal = (text) =>
  new Paragraph({
    children: [new TextRun({ text, size: 22 })],
    spacing: { after: 100 }
  });

// ---------------- TABLE BUILDER ----------------
function createTable(data) {
  return new Table({
    width: { size: 100, type: WidthType.PERCENTAGE },
    rows: [
      new TableRow({
        children: Object.keys(data[0]).map(
          (key) =>
            new TableCell({
              children: [
                new Paragraph({
                  children: [
                    new TextRun({
                      text: key,
                      bold: true
                    })
                  ]
                })
              ]
            })
        )
      }),
      ...data.map(
        (item) =>
          new TableRow({
            children: Object.values(item).map(
              (val) =>
                new TableCell({
                  children: [new Paragraph(String(val))]
                })
            )
          })
      )
    ]
  });
}

// ---------------- DOCUMENT CONTENT ----------------
const children = [];

// LOGO
if (logo) {
  children.push(
    new Paragraph({
      children: [
        new ImageRun({
          data: logo,
          transformation: {
            width: 120,
            height: 40
          }
        })
      ]
    })
  );
}

// TITLE
children.push(
  new Paragraph({
    children: [
      new TextRun({
        text: "UrbanRoof Detailed Diagnostic Report",
        bold: true,
        size: 40
      })
    ],
    spacing: { after: 300 }
  })
);

// ---------------- SUMMARY ----------------
if (report.summary) {
  children.push(heading("1. Summary"));
  children.push(normal(report.summary));
}

// ---------------- OBSERVATIONS ----------------
if (report.observations) {
  children.push(heading("2. Observations"));

  report.observations.forEach((obs, i) => {
    children.push(subHeading(`Observation ${i + 1}`));
    children.push(normal(`Area: ${obs.area}`));
    children.push(normal(`Issue: ${obs.issue}`));
    children.push(normal(`Severity: ${obs.severity}`));
    children.push(normal(`Recommendation: ${obs.recommendation}`));
  });
}

// ---------------- ROOT CAUSE ----------------
if (report.root_cause) {
  children.push(heading("3. Root Cause Analysis"));
  children.push(normal(report.root_cause));
}

// ---------------- RECOMMENDATIONS ----------------
if (report.recommendations) {
  children.push(heading("4. Recommendations"));

  report.recommendations.forEach((rec, i) => {
    children.push(normal(`${i + 1}. ${rec}`));
  });
}

// ---------------- SAVE DOC ----------------
const doc = new Document({
  sections: [
    {
      children
    }
  ]
});

// Create output folder
const outputDir = path.join(__dirname, "outputs");
if (!fs.existsSync(outputDir)) {
  fs.mkdirSync(outputDir);
}

const filePath = path.join(outputDir, "UrbanRoof_DDR_Flat103.docx");

Packer.toBuffer(doc).then((buffer) => {
  fs.writeFileSync(filePath, buffer);
  console.log("✅ Report Generated Successfully!");
});