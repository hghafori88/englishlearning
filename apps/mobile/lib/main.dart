import 'package:material_ui/material_ui.dart';

void main() {
  runApp(const EnglishLearningApp());
}

class EnglishLearningApp extends StatelessWidget {
  const EnglishLearningApp({super.key});

  @override
  Widget build(BuildContext context) {
    final colorScheme = ColorScheme.fromSeed(
      seedColor: const Color(0xFF087F8C),
      brightness: Brightness.light,
    );

    return MaterialApp(
      title: 'English Adventure',
      debugShowCheckedModeBanner: false,
      theme: ThemeData(
        useMaterial3: true,
        colorScheme: colorScheme,
        scaffoldBackgroundColor: const Color(0xFFF4F8F8),
        textTheme: Theme.of(context).textTheme.apply(
              bodyColor: const Color(0xFF173042),
              displayColor: const Color(0xFF173042),
            ),
      ),
      home: const AdventureHomePage(),
    );
  }
}

class AdventureHomePage extends StatelessWidget {
  const AdventureHomePage({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: SafeArea(
        child: Center(
          child: ConstrainedBox(
            constraints: const BoxConstraints(maxWidth: 720),
            child: SingleChildScrollView(
              padding: const EdgeInsets.all(24),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.stretch,
                children: [
                  const _HomeHeader(),
                  const SizedBox(height: 28),
                  Container(
                    padding: const EdgeInsets.all(24),
                    decoration: BoxDecoration(
                      gradient: const LinearGradient(
                        begin: Alignment.topLeft,
                        end: Alignment.bottomRight,
                        colors: [Color(0xFF087F8C), Color(0xFF42A5A2)],
                      ),
                      borderRadius: BorderRadius.circular(28),
                    ),
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        const Text(
                          'YOUR NEXT LITTLE ADVENTURE',
                          style: TextStyle(
                            color: Colors.white,
                            fontWeight: FontWeight.w700,
                            letterSpacing: 1.1,
                            fontSize: 12,
                          ),
                        ),
                        const SizedBox(height: 12),
                        const Text(
                          'Ready for an English adventure?',
                          style: TextStyle(
                            color: Colors.white,
                            fontSize: 28,
                            height: 1.15,
                            fontWeight: FontWeight.w800,
                          ),
                        ),
                        const SizedBox(height: 10),
                        Text(
                          'Learn a few new words through a short, friendly activity.',
                          style: TextStyle(
                            color: Colors.white.withValues(alpha: 0.94),
                            fontSize: 16,
                            height: 1.4,
                          ),
                        ),
                        const SizedBox(height: 22),
                        FilledButton.icon(
                          onPressed: () {
                            Navigator.of(context).push(
                              MaterialPageRoute<void>(
                                builder: (_) => const PracticePage(),
                              ),
                            );
                          },
                          icon: const Icon(Icons.play_arrow_rounded),
                          label: const Text('Start a mini lesson'),
                          style: FilledButton.styleFrom(
                            backgroundColor: Colors.white,
                            foregroundColor: const Color(0xFF075C66),
                            padding: const EdgeInsets.symmetric(
                              horizontal: 20,
                              vertical: 16,
                            ),
                          ),
                        ),
                      ],
                    ),
                  ),
                  const SizedBox(height: 28),
                  const Text(
                    'A little learning, a little fun',
                    style: TextStyle(fontSize: 20, fontWeight: FontWeight.w800),
                  ),
                  const SizedBox(height: 14),
                  const _FeatureTile(
                    icon: Icons.touch_app_rounded,
                    title: 'Tap to answer',
                    description: 'Choose a word or picture. You do not need to speak.',
                    color: Color(0xFFE0F2F1),
                    iconColor: Color(0xFF087F8C),
                  ),
                  const SizedBox(height: 10),
                  const _FeatureTile(
                    icon: Icons.cloud_off_rounded,
                    title: 'Practice offline',
                    description: 'This starter activity works without an internet connection.',
                    color: Color(0xFFFFF1D6),
                    iconColor: Color(0xFF9A6700),
                  ),
                  const SizedBox(height: 10),
                  const _FeatureTile(
                    icon: Icons.favorite_rounded,
                    title: 'Kind encouragement',
                    description: 'Every try is part of learning. You can try again.',
                    color: Color(0xFFFFE7EC),
                    iconColor: Color(0xFFB63D5B),
                  ),
                  const SizedBox(height: 20),
                  const Text(
                    'One small step at a time.',
                    textAlign: TextAlign.center,
                    style: TextStyle(
                      color: Color(0xFF5C7180),
                      fontSize: 14,
                      fontWeight: FontWeight.w600,
                    ),
                  ),
                ],
              ),
            ),
          ),
        ),
      ),
    );
  }
}

class _HomeHeader extends StatelessWidget {
  const _HomeHeader();

  @override
  Widget build(BuildContext context) {
    return Row(
      children: [
        Container(
          width: 52,
          height: 52,
          decoration: BoxDecoration(
            color: const Color(0xFFD8F1EF),
            borderRadius: BorderRadius.circular(18),
          ),
          child: const Icon(
            Icons.explore_rounded,
            color: Color(0xFF087F8C),
            size: 30,
          ),
        ),
        const SizedBox(width: 14),
        const Expanded(
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Text(
                'ENGLISH ADVENTURE',
                style: TextStyle(
                  color: Color(0xFF087F8C),
                  letterSpacing: 1.2,
                  fontSize: 11,
                  fontWeight: FontWeight.w800,
                ),
              ),
              SizedBox(height: 3),
              Text(
                'Hello, little explorer!',
                style: TextStyle(fontSize: 18, fontWeight: FontWeight.w800),
              ),
            ],
          ),
        ),
        const Icon(Icons.stars_rounded, color: Color(0xFFE0A52B), size: 30),
      ],
    );
  }
}

class _FeatureTile extends StatelessWidget {
  const _FeatureTile({
    required this.icon,
    required this.title,
    required this.description,
    required this.color,
    required this.iconColor,
  });

  final IconData icon;
  final String title;
  final String description;
  final Color color;
  final Color iconColor;

  @override
  Widget build(BuildContext context) {
    return Container(
      padding: const EdgeInsets.all(16),
      decoration: BoxDecoration(
        color: Colors.white,
        borderRadius: BorderRadius.circular(20),
        border: Border.all(color: const Color(0xFFE5ECEC)),
      ),
      child: Row(
        children: [
          Container(
            width: 46,
            height: 46,
            decoration: BoxDecoration(
              color: color,
              borderRadius: BorderRadius.circular(15),
            ),
            child: Icon(icon, color: iconColor, size: 25),
          ),
          const SizedBox(width: 14),
          Expanded(
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(title, style: const TextStyle(fontWeight: FontWeight.w800)),
                const SizedBox(height: 4),
                Text(
                  description,
                  style: const TextStyle(
                    color: Color(0xFF5C7180),
                    height: 1.35,
                  ),
                ),
              ],
            ),
          ),
        ],
      ),
    );
  }
}

class PracticeQuestion {
  const PracticeQuestion({
    required this.prompt,
    required this.answers,
    required this.correctAnswer,
    required this.encouragement,
  });

  final String prompt;
  final List<String> answers;
  final String correctAnswer;
  final String encouragement;
}

const _questions = <PracticeQuestion>[
  PracticeQuestion(
    prompt: 'Which word means hello?',
    answers: ['Goodbye', 'Hello', 'Thank you'],
    correctAnswer: 'Hello',
    encouragement: 'Hello! You found the greeting.',
  ),
  PracticeQuestion(
    prompt: 'Which colour is RED?',
    answers: ['Blue', 'Green', 'Red'],
    correctAnswer: 'Red',
    encouragement: 'That is red. Great looking!',
  ),
  PracticeQuestion(
    prompt: 'Which animal says “meow”?',
    answers: ['Duck', 'Cat', 'Dog'],
    correctAnswer: 'Cat',
    encouragement: 'Meow! You found the cat.',
  ),
];

class PracticePage extends StatefulWidget {
  const PracticePage({super.key});

  @override
  State<PracticePage> createState() => _PracticePageState();
}

class _PracticePageState extends State<PracticePage> {
  int _questionIndex = 0;
  String? _selectedAnswer;
  bool _completed = false;

  PracticeQuestion get _question => _questions[_questionIndex];

  void _selectAnswer(String answer) {
    if (_selectedAnswer != null) {
      return;
    }
    setState(() {
      _selectedAnswer = answer;
    });
  }

  void _tryAgain() {
    setState(() {
      _selectedAnswer = null;
    });
  }

  void _continue() {
    if (_questionIndex == _questions.length - 1) {
      setState(() {
        _completed = true;
      });
      return;
    }
    setState(() {
      _questionIndex += 1;
      _selectedAnswer = null;
    });
  }

  @override
  Widget build(BuildContext context) {
    if (_completed) {
      return _CompletionPage(
        onRestart: () {
          setState(() {
            _questionIndex = 0;
            _selectedAnswer = null;
            _completed = false;
          });
        },
      );
    }

    final isCorrect = _selectedAnswer == _question.correctAnswer;

    return Scaffold(
      appBar: AppBar(
        title: const Text('Mini lesson'),
        backgroundColor: Colors.transparent,
      ),
      body: SafeArea(
        child: Center(
          child: ConstrainedBox(
            constraints: const BoxConstraints(maxWidth: 620),
            child: Padding(
              padding: const EdgeInsets.all(24),
              child: SingleChildScrollView(
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.stretch,
                  children: [
                  Text(
                    'ACTIVITY ${_questionIndex + 1} OF ${_questions.length}',
                    style: const TextStyle(
                      color: Color(0xFF087F8C),
                      fontWeight: FontWeight.w800,
                      letterSpacing: 1,
                    ),
                  ),
                  const SizedBox(height: 10),
                  ClipRRect(
                    borderRadius: BorderRadius.circular(20),
                    child: LinearProgressIndicator(
                      value: (_questionIndex + 1) / _questions.length,
                      minHeight: 8,
                      backgroundColor: const Color(0xFFDCE8E8),
                    ),
                  ),
                  const SizedBox(height: 34),
                  Container(
                    padding: const EdgeInsets.all(24),
                    decoration: BoxDecoration(
                      color: Colors.white,
                      borderRadius: BorderRadius.circular(28),
                      border: Border.all(color: const Color(0xFFE5ECEC)),
                    ),
                    child: Column(
                      children: [
                        const Icon(
                          Icons.lightbulb_circle_rounded,
                          color: Color(0xFFE4A92B),
                          size: 62,
                        ),
                        const SizedBox(height: 18),
                        Text(
                          _question.prompt,
                          textAlign: TextAlign.center,
                          style: const TextStyle(
                            fontSize: 25,
                            height: 1.2,
                            fontWeight: FontWeight.w800,
                          ),
                        ),
                        const SizedBox(height: 24),
                        for (final answer in _question.answers) ...[
                          SizedBox(
                            width: double.infinity,
                            child: OutlinedButton(
                              onPressed: _selectedAnswer == null
                                  ? () => _selectAnswer(answer)
                                  : null,
                              style: OutlinedButton.styleFrom(
                                padding: const EdgeInsets.symmetric(vertical: 16),
                                side: BorderSide(
                                  color: _selectedAnswer == answer
                                      ? (isCorrect
                                          ? const Color(0xFF16845B)
                                          : const Color(0xFFB86A20))
                                      : const Color(0xFFD5E1E1),
                                  width: 1.5,
                                ),
                                foregroundColor: const Color(0xFF173042),
                              ),
                              child: Text(
                                answer,
                                style: const TextStyle(
                                  fontSize: 18,
                                  fontWeight: FontWeight.w700,
                                ),
                              ),
                            ),
                          ),
                          const SizedBox(height: 10),
                        ],
                      ],
                    ),
                  ),
                  if (_selectedAnswer != null) ...[
                    const SizedBox(height: 18),
                    Container(
                      padding: const EdgeInsets.all(16),
                      decoration: BoxDecoration(
                        color: isCorrect
                            ? const Color(0xFFE2F4E9)
                            : const Color(0xFFFFF1DE),
                        borderRadius: BorderRadius.circular(18),
                      ),
                      child: Text(
                        isCorrect
                            ? _question.encouragement
                            : 'Good try! Have another go.',
                        textAlign: TextAlign.center,
                        style: TextStyle(
                          color: isCorrect
                              ? const Color(0xFF176B43)
                              : const Color(0xFF8A5412),
                          fontWeight: FontWeight.w700,
                          fontSize: 16,
                        ),
                      ),
                    ),
                    const SizedBox(height: 18),
                    if (isCorrect)
                      FilledButton(
                        onPressed: _continue,
                        child: Text(
                          _questionIndex == _questions.length - 1
                              ? 'Finish mini lesson'
                              : 'Next activity',
                        ),
                      )
                    else
                      OutlinedButton(
                        onPressed: _tryAgain,
                        child: const Text('Try again'),
                      ),
                  ] else
                    const SizedBox(height: 18),
                  ],
                ),
              ),
            ),
          ),
        ),
      ),
    );
  }
}

class _CompletionPage extends StatelessWidget {
  const _CompletionPage({required this.onRestart});

  final VoidCallback onRestart;

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: SafeArea(
        child: Center(
          child: Padding(
            padding: const EdgeInsets.all(28),
            child: Column(
              mainAxisAlignment: MainAxisAlignment.center,
              children: [
                const Icon(Icons.celebration_rounded, size: 82, color: Color(0xFFE4A92B)),
                const SizedBox(height: 20),
                const Text(
                  'Mini lesson complete!',
                  textAlign: TextAlign.center,
                  style: TextStyle(fontSize: 28, fontWeight: FontWeight.w800),
                ),
                const SizedBox(height: 12),
                const Text(
                  'You took three little steps in English today. Well done for trying!',
                  textAlign: TextAlign.center,
                  style: TextStyle(fontSize: 16, height: 1.45, color: Color(0xFF5C7180)),
                ),
                const SizedBox(height: 28),
                FilledButton.icon(
                  onPressed: onRestart,
                  icon: const Icon(Icons.replay_rounded),
                  label: const Text('Play again'),
                ),
                TextButton(
                  onPressed: () => Navigator.of(context).pop(),
                  child: const Text('Back to adventure'),
                ),
              ],
            ),
          ),
        ),
      ),
    );
  }
}
