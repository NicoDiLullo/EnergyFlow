'''
A new bridge function to integrate ParticleLoader with EnergyFlow.

This should provide access to more datasets in EnergyFlow, and make future integrations 
easier.
'''

def load(dataset, num_samples, cache_dir, **options):
    '''
    Delegate dataset loading to ParticleLoader.
    '''
    try:
        import particleloader as pl
    except ImportError:
        raise ImportError("ParticleLoader is required for this function.")
    return pl.load(dataset, num_samples, cache_dir=cache_dir, **options)
