// @ts-check
// The shared max-models docs setup (@max-models/maxpages): served at
// https://max-models.github.io/globalplasma/, with math, the API reference and a link check.
import { defineDocs } from '@max-models/maxpages';

export default defineDocs({
	repo: 'globalplasma',
	title: 'globalplasma',
	description: 'Global (0D) models of low-temperature plasmas: reactions, species, balances and the ionization region model.',
	pythonPackage: 'globalplasma',
	// the method cards: a Numerics section with one page per module, in the order of the model
	methodcard: {
		pages: true,
		index: true,
		labels: {
			'globalplasma.reactions': 'Reactions',
			'globalplasma.global_model': 'Global model',
			'globalplasma.cr': 'OpenCR rates',
			'globalplasma.neutralizer': 'Neutralizer',
			'globalplasma.driver': 'RF driver (0D)',
			'globalplasma.magnetron': 'Magnetron',
			'globalplasma.irm': 'Ionization region model',
		},
	},
	nav: [
		{ label: 'Getting started', link: '/getting-started/installation/' },
		{ label: 'Examples', link: '/examples/' },
		{ label: 'Numerics', link: '/numerics/' },
		{ label: 'Development', link: '/development/docs/' },
		{ label: 'API', link: '/api/globalplasma/' },
	],
	sidebar: [
		{
			label: 'Getting started',
			items: [
				{ label: 'Installation', slug: 'getting-started/installation' },
				{ label: 'Quickstart', slug: 'getting-started/quickstart' },
				{ label: 'Live demo', slug: 'getting-started/live-demo' },
			],
		},
		{
			label: 'Examples',
			items: [
				{ autogenerate: { directory: 'examples' } },
				{ label: 'Scripts', items: [{ autogenerate: { directory: 'example-scripts' } }] },
			],
		},
		{
			label: 'Development',
			items: [
				{ label: 'Building the docs', slug: 'development/docs' },
				{ label: 'Publishing', slug: 'development/publishing' },
			],
		},
	],
});
