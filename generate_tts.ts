import { ElevenLabsClient } from "elevenlabs";

const getApiKey = () => {
  if (Bun.env.ELEVENLABS_API_KEY == "") {
    throw "No api key in env";
  }

  return Bun.env.ELEVENLABS_API_KEY;
}

// Get text and output path from command line arguments
const text = Bun.argv[2];
const outputPath = Bun.argv[3] || "./output.mp3";

if (!text) {
  console.error("Usage: bun index.ts <text> [output-path]");
  process.exit(1);
}

const client = new ElevenLabsClient({ apiKey: getApiKey() });

const speech = await client.textToSpeech.convert("CLrOIc4387Te6zgQGxeh", {
  text: `<lang xml:lang="de">${text}</lang>`,
  model_id: "eleven_multilingual_v2",
  voice_settings: {
    speed: 0.87,
    stability: 0.8,
    use_speaker_boost: true,
  }
});

// Collect audio chunks from the stream
const chunks: Uint8Array[] = [];
for await (const chunk of speech) {
  chunks.push(chunk);
}

// Combine all chunks into a single buffer
const audioBuffer = Buffer.concat(chunks);

// Save to MP3 file using Bun's native API
await Bun.write(outputPath, audioBuffer);

console.log(outputPath);
