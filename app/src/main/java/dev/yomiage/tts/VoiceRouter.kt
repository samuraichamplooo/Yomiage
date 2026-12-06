package dev.yomiage.tts

import android.content.Context
import android.os.Handler
import android.os.Looper
import android.os.SystemClock
import android.widget.Toast
import dev.yomiage.data.Voice
import dev.yomiage.data.VoiceEngine
import dev.yomiage.data.Voices

/**
 * Makes speech with whichever engine the voice belongs to, all on the phone: Kokoro, or Supertonic
 * (read with Kokoro's Heart until its voices are downloaded).
 */
object VoiceRouter {
    private const val SR = 24000
    private const val NOTICE_EVERY_MS = 60 * 60_000L
    private val main = Handler(Looper.getMainLooper())

    @Volatile private var lastSupertonicNotice = 0L

    /** Samples in [-1, 1] at 24 kHz, or null if no voice pack is installed to read with. */
    fun synth(context: Context, text: String, voice: Voice, speed: Float): FloatArray? {
        return when (voice.engine) {
            VoiceEngine.KOKORO -> KokoroEngine.synth(context, text, voice, speed)
            VoiceEngine.SUPERTONIC -> {
                val r = SupertonicEngine.synth(context, text, voice.remote.toIntOrNull() ?: 0, speed)
                if (r == null) {
                    val now = SystemClock.elapsedRealtime()
                    if (lastSupertonicNotice == 0L || now - lastSupertonicNotice > NOTICE_EVERY_MS) {
                        lastSupertonicNotice = now
                        toast(context, "Download the Supertonic voices first (Voice settings). Reading with Heart for now.")
                    }
                    KokoroEngine.synth(context, text, Voices.fallback, speed)
                } else {
                    Resample.to(r.first, r.second, SR)
                }
            }
        }
    }

    private fun toast(context: Context, message: String) {
        val app = context.applicationContext
        main.post { Toast.makeText(app, message, Toast.LENGTH_LONG).show() }
    }
}
