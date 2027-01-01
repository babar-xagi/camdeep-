<script lang="ts">
	import { onMount } from 'svelte';
	import { apiGet, mediaUrl } from '#lib/api';

	type HomeData = {
		hero: { title: string; subtitle: string; description: string; cta_button_text: string };
		features: { id: number; title: string; description: string; icon: string | null }[];
		skills: { slug: string; name: string; short_description: string; icon: string | null }[];
		testimonials: { id: number; author_name: string; author_title: string | null; content: string }[];
		recent_posts: { slug: string; title: string; excerpt: string; featured_image_url: string | null }[];
		stats: { skills: number; schools: number; programs: number };
	};

	let data = $state<HomeData | null>(null);
	let error = $state('');

	onMount(async () => {
		try {
			data = await apiGet<HomeData>('/home');
		} catch (err) {
			error = err instanceof Error ? err.message : 'Unable to load the homepage.';
		}
	});
</script>

{#if error}
	<p class="page text-red-700">{error}</p>
{:else if !data}
	<p class="page">Loading CAMDEEP...</p>
{:else}
	<section class="hero-panel mx-3 mt-6 rounded-[2.2rem]">
		<div class="relative z-10 mx-auto grid max-w-6xl gap-10 px-6 py-16 md:grid-cols-[1.15fr_0.85fr] md:items-center md:py-20">
			<div>
				<p class="eyebrow eyebrow-gold">Grades 6-10</p>
				<h1 class="mt-5 text-5xl leading-[0.95] md:text-7xl">{data.hero.title}</h1>
				<p class="mt-5 text-xl text-white/80">{data.hero.subtitle}</p>
				<p class="mt-5 max-w-xl text-white/70">{data.hero.description}</p>
				<div class="mt-8 flex flex-wrap gap-3">
					<a href="/programs" class="btn btn-gold">{data.hero.cta_button_text}</a>
					<a href="/schools" class="btn btn-ghost">Partner schools</a>
				</div>
			</div>
			<div class="grid gap-4">
				<div class="grid grid-cols-3 gap-3">
					{#each [['Core skills', data.stats.skills], ['Programs', data.stats.programs], ['Schools', data.stats.schools]] as [label, value]}
						<div class="rounded-3xl border border-white/10 bg-white/10 p-4 text-center backdrop-blur">
							<p class="font-display text-4xl text-gold">{value}</p>
							<p class="mt-1 text-xs uppercase tracking-[0.16em] text-white/65">{label}</p>
						</div>
					{/each}
				</div>
				<div class="rounded-[1.8rem] border border-white/10 bg-white/8 p-6 backdrop-blur">
					<p class="text-sm font-semibold uppercase tracking-[0.18em] text-gold">Classroom rhythm</p>
					<p class="mt-3 text-lg text-white/85">Seven skill chapters, two projects each, and trainer visits twice a month.</p>
				</div>
			</div>
		</div>
	</section>

	<section class="page">
		<p class="eyebrow">The framework</p>
		<h2 class="mt-4 text-4xl md:text-5xl">Seven skills for real classrooms</h2>
		<div class="mt-8 grid gap-4 md:grid-cols-2 lg:grid-cols-4">
			{#each data.skills as skill}
				<a href={`/skills/${skill.slug}`} class="card card-hover p-5">
					<div class="icon-chip">{skill.icon}</div>
					<h3 class="mt-4 text-xl">{skill.name}</h3>
					<p class="mt-2 text-sm leading-6 text-navy/70">{skill.short_description}</p>
				</a>
			{/each}
		</div>
	</section>

	{#if data.features.length}
		<section class="page">
			<div class="rounded-[2rem] bg-sand px-6 py-12 md:px-10">
				<p class="eyebrow">Why CAMDEEP</p>
				<h2 class="mt-4 text-4xl">Why schools choose CAMDEEP</h2>
				<div class="mt-8 grid gap-5 md:grid-cols-3">
					{#each data.features as feature}
						<div class="card p-6">
							<div class="icon-chip">{feature.icon}</div>
							<h3 class="mt-4 text-2xl">{feature.title}</h3>
							<p class="mt-2 text-navy/70">{feature.description}</p>
						</div>
					{/each}
				</div>
			</div>
		</section>
	{/if}

	{#if data.testimonials.length}
		<section class="page">
			<p class="eyebrow">Classroom voices</p>
			<h2 class="mt-4 text-4xl">Voices from the classroom</h2>
			<div class="mt-8 grid gap-5 md:grid-cols-3">
				{#each data.testimonials as item}
					<blockquote class="card p-6">
						<p class="text-lg leading-7 text-navy/80">“{item.content}”</p>
						<footer class="mt-5 font-semibold">{item.author_name}</footer>
						<p class="text-sm text-navy/55">{item.author_title}</p>
					</blockquote>
				{/each}
			</div>
		</section>
	{/if}

	{#if data.recent_posts.length}
		<section class="page pb-6">
			<div class="flex items-end justify-between gap-4">
				<div>
					<p class="eyebrow">Journal</p>
					<h2 class="mt-4 text-4xl">Latest notes</h2>
				</div>
				<a href="/blog" class="font-semibold text-blue">Read the blog</a>
			</div>
			<div class="mt-8 grid gap-5 md:grid-cols-3">
				{#each data.recent_posts as post}
					<a href={`/blog/${post.slug}`} class="card card-hover overflow-hidden">
						{#if post.featured_image_url}
							<img src={mediaUrl(post.featured_image_url)} alt="" class="h-44 w-full object-cover" />
						{/if}
						<div class="p-5">
							<h3 class="text-xl">{post.title}</h3>
							<p class="mt-2 text-sm leading-6 text-navy/70">{post.excerpt}</p>
						</div>
					</a>
				{/each}
			</div>
		</section>
	{/if}
{/if}
