# 6-Tier API Fallback System

## Overview
Your website now has a **6-tier API fallback system** that automatically tries multiple API keys in sequence. If one API key fails or returns an error, the system automatically moves to the next tier until it finds a working API.

## How It Works

### Automatic Fallback Flow:
```
User sends a message
    ↓
Try Tier 1 API → ❌ Failed
    ↓
Try Tier 2 API → ❌ Failed
    ↓
Try Tier 3 API → ❌ Failed
    ↓
Try Tier 4 API → ✅ Success!
    ↓
Return response to user
```

## Configuration

### Current Setup (in `.env` file):

**Tier 1:** Primary OpenRouter API
- `OPENROUTER_API_KEY` - Your first API key
- `OPENROUTER_MODEL` - Model: `deepseek/deepseek-r1-0528`

**Tier 2:** Secondary OpenRouter API
- `OPENROUTER_API_KEY_2` - Your second API key
- `OPENROUTER_MODEL_2` - Model: `openai/gpt-oss-120b`

**Tier 3:** Third OpenRouter API
- `OPENROUTER_API_KEY_3` - Add your third API key here
- `OPENROUTER_MODEL_3` - Model: `google/gemini-2.0-flash-exp:free`

**Tier 4:** Fourth OpenRouter API
- `OPENROUTER_API_KEY_4` - Add your fourth API key here
- `OPENROUTER_MODEL_4` - Model: `meta-llama/llama-3.2-3b-instruct:free`

**Tier 5:** Fifth OpenRouter API
- `OPENROUTER_API_KEY_5` - Add your fifth API key here
- `OPENROUTER_MODEL_5` - Model: `microsoft/phi-3-mini-128k-instruct:free`

**Tier 6:** Gemini Fallback (Final Safety Net)
- `GEMINI_API_KEY_6` - Your Gemini API key (already configured)
- This is your last resort if all OpenRouter APIs fail

## Adding Your API Keys

### Step 1: Get API Keys
1. **OpenRouter Keys**: Visit [openrouter.ai](https://openrouter.ai) and create an account
2. Generate multiple API keys (you can create up to 6 different keys)
3. Each key can use different models

### Step 2: Update `.env` File
Open your `.env` file and replace the placeholder values:

```env
# Replace these placeholders with your actual API keys:
OPENROUTER_API_KEY_3=sk-or-v1-YOUR_ACTUAL_KEY_HERE
OPENROUTER_API_KEY_4=sk-or-v1-YOUR_ACTUAL_KEY_HERE
OPENROUTER_API_KEY_5=sk-or-v1-YOUR_ACTUAL_KEY_HERE
```

### Step 3: Restart Your Server
After updating the `.env` file, restart your Flask server:
```bash
# Stop the server (Ctrl+C)
# Then start it again
python app.py
```

## Monitoring

### Check Logs
When you start the server, you'll see which tiers are initialized:
```
✓ Tier 1 initialized: deepseek/deepseek-r1-0528
✓ Tier 2 initialized: openai/gpt-oss-120b
✗ Tier 3 failed to initialize: Invalid API key
✓ Tier 4 initialized: meta-llama/llama-3.2-3b-instruct:free
Total AI tiers available: 3
```

### During Usage
When a user sends a message, you'll see:
```
🔄 Attempting Tier 1 (OpenRouter - deepseek/deepseek-r1-0528)...
⚠ Tier 1 returned an error response. Trying next tier...
🔄 Attempting Tier 2 (OpenRouter - openai/gpt-oss-120b)...
✓ Tier 2 succeeded!
```

## Benefits

✅ **High Availability**: If one API fails, the system automatically tries the next
✅ **Rate Limit Protection**: If you hit rate limits on one API, it switches to another
✅ **Cost Optimization**: Use free tiers first, then fall back to paid tiers
✅ **Zero Downtime**: Users never see errors - the system handles failures automatically
✅ **Flexible**: Add or remove tiers as needed

## Recommended Models

### Free Models (Good for Tier 3-5):
- `google/gemini-2.0-flash-exp:free` - Fast and capable
- `meta-llama/llama-3.2-3b-instruct:free` - Good for general tasks
- `microsoft/phi-3-mini-128k-instruct:free` - Large context window
- `qwen/qwen-2-7b-instruct:free` - Multilingual support

### Paid Models (Good for Tier 1-2):
- `deepseek/deepseek-r1-0528` - Advanced reasoning
- `openai/gpt-4o` - Most capable
- `anthropic/claude-3.5-sonnet` - Great for complex tasks
- `google/gemini-pro-1.5` - Multimodal capabilities

## Troubleshooting

### Problem: "All AI tiers failed!"
**Solution**: 
1. Check if at least one API key is valid
2. Verify your internet connection
3. Check if you have credits/quota remaining on your API keys

### Problem: Tier not initializing
**Solution**:
1. Make sure the API key doesn't contain spaces
2. Verify the key format is correct (starts with `sk-or-v1-` for OpenRouter)
3. Check if the placeholder text is still there (e.g., `your_third_api_key_here`)

### Problem: Slow responses
**Solution**:
1. Move faster models to earlier tiers
2. Use models with `:free` suffix for unlimited requests
3. Consider using smaller models for simple queries

## Example Usage

### Scenario: Testing the Fallback System
1. Start with all 6 API keys configured
2. Intentionally break Tier 1 by using an invalid key
3. Send a message - the system will automatically use Tier 2
4. You'll see the fallback in action in the logs!

### Scenario: Cost Optimization
1. Tier 1-3: Use free models
2. Tier 4-5: Use paid models with better quality
3. Tier 6: Gemini as final fallback
4. Most requests will be handled by free tiers, saving costs!

## Need Help?

- Check the `auth_debug.log` file for detailed error messages
- Verify your `.env` file has no syntax errors
- Make sure you've restarted the server after making changes
- Test individual API keys using the OpenRouter playground first

---

**Last Updated**: January 2026
**Version**: 1.0
