using Bonsai;
using System;
using System.ComponentModel;
using System.Reactive.Linq;

[Combinator]
[Description("Advances the trial index if the same index has been emitted more than MaxConsecutiveTrials times in a row.")]
[WorkflowElementCategory(ElementCategory.Transform)]
public class LimitConsecutiveIndex
{
    [Description("The maximum number of times the same index can be emitted in a row. If not specified, indices are passed through unchanged.")]
    public int? MaxConsecutiveTrials { get; set; }

    public IObservable<int> Process(IObservable<int> source)
    {
        // History is kept per subscription so that it resets for each trial set
        return Observable.Defer(() =>
        {
            int? lastIndex = null;
            var count = 0;
            return source.Select(index =>
            {
                count = index == lastIndex ? count + 1 : 1;
                if (MaxConsecutiveTrials.HasValue && count > MaxConsecutiveTrials.Value)
                {
                    index++;
                    count = 1;
                }

                lastIndex = index;
                return index;
            });
        });
    }
}