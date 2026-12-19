package nz.luke.tabletdaw

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.*
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Modifier
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.unit.dp

/** Tablet-first DAW shell: transport, track headers, timeline lanes.
 *  Phase 0 skeleton - the audio engine (Oboe) and import land in Phase 1,
 *  mirroring the working web prototype in /prototype. */
class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContent { DawTheme { DawScreen() } }
    }
}

@Composable
fun DawTheme(content: @Composable () -> Unit) {
    MaterialTheme(colorScheme = darkColorScheme(
        primary = Color(0xFF4DA3FF), background = Color(0xFF1C1E22),
        surface = Color(0xFF2A2D33), onBackground = Color(0xFFE8EAF0)
    ), content = content)
}

data class TrackUi(val name: String, val color: Color)

@Composable
fun DawScreen() {
    var playing by remember { mutableStateOf(false) }
    var bpm by remember { mutableStateOf(120) }
    val tracks = remember {
        listOf(
            TrackUi("Drums", Color(0xFF4DA3FF)), TrackUi("Bass", Color(0xFF37C978)),
            TrackUi("Keys", Color(0xFFF5C542)), TrackUi("Vocal", Color(0xFFFF7A59))
        )
    }
    Column(Modifier.fillMaxSize().background(MaterialTheme.colorScheme.background)) {
        Row(Modifier.fillMaxWidth().padding(12.dp), horizontalArrangement = Arrangement.spacedBy(10.dp)) {
            Button(onClick = { playing = !playing }) { Text(if (playing) "Pause" else "Play") }
            OutlinedButton(onClick = { playing = false }) { Text("Stop") }
            Text("1.1.1", style = MaterialTheme.typography.headlineSmall)
            Text("$bpm BPM", style = MaterialTheme.typography.titleMedium)
            Spacer(Modifier.weight(1f))
            OutlinedButton(onClick = { /* Phase 1: file picker for stems/MIDI */ }) { Text("Import stems / MIDI") }
        }
        HorizontalDivider()
        tracks.forEach { track ->
            Row(Modifier.fillMaxWidth().height(92.dp)) {
                Column(Modifier.width(230.dp).padding(10.dp)) {
                    Text(track.name, style = MaterialTheme.typography.titleMedium)
                    Row(horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                        OutlinedButton(onClick = {}) { Text("M") }
                        OutlinedButton(onClick = {}) { Text("S") }
                    }
                }
                Canvas(Modifier.weight(1f).fillMaxHeight().background(Color(0xFF22252B))) {
                    // Placeholder waveform + bar lines; real peaks come from decoded audio.
                    val bars = 16; val barW = size.width / bars
                    for (i in 0..bars) drawLine(Color(0xFF2C3038), Offset(i * barW, 0f), Offset(i * barW, size.height))
                    val mid = size.height / 2
                    for (x in 0 until size.width.toInt() step 3) {
                        val amp = (kotlin.math.sin(x * 0.05) * 0.5 + 0.5) * mid * 0.8
                        drawLine(track.color, Offset(x.toFloat(), mid - amp.toFloat()), Offset(x.toFloat(), mid + amp.toFloat()))
                    }
                }
            }
            HorizontalDivider()
        }
    }
}
