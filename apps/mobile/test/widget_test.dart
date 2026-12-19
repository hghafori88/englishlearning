import 'package:englishlearning_mobile/main.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  testWidgets('child can start a mini lesson and answer a question', (tester) async {
    await tester.pumpWidget(const EnglishLearningApp());

    expect(find.text('Ready for an English adventure?'), findsOneWidget);
    await tester.tap(find.text('Start a mini lesson'));
    await tester.pumpAndSettle();

    expect(find.text('Which word means hello?'), findsOneWidget);
    await tester.tap(find.text('Hello'));
    await tester.pumpAndSettle();

    expect(find.text('Hello! You found the greeting.'), findsOneWidget);
    await tester.ensureVisible(find.text('Next activity'));
    await tester.pumpAndSettle();
    await tester.tap(find.text('Next activity'));
    await tester.pumpAndSettle();

    expect(find.text('Which colour is RED?'), findsOneWidget);
  });
}
